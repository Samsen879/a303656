#!/usr/bin/env python3
"""Independent H91 clipped count, exact first-four, and a real signed wrap."""
from ast import Assign, Name, literal_eval, parse
from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, gcd, lcm, prod
from pathlib import Path
from re import fullmatch
from runpy import run_path
import sys

PINS={
    "PROOF.md":"8a336efb50d8c98a562646cecf5ad177deb90cb53806a66fc66485ddca7342fe",
    "h91_six_row_clipped_windows.py":"b665c8ae25ba79bd49de8025ce878c1d3986623b60b990c21564eab5468029a2",
    "h91_first_joint_odd_veto.py":"d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c",
    "ROOT_REPLAY.txt":"1d763f2675d283629e8973325b88164f756ff7d0cf7362297cdea335fd690ceb",
}
HELPER="0f086bb28d03ecc68e301f40280bd433eea888107f9b22a2db7f00c61f4e5560"
MODES=((1,)*6,(3,)*6,(1,3,1,3,1,3))
EARLIEST=107671037103


def read(path,pin):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==pin,path
    return raw


def native_params(raw):
    values={}
    for node in parse(raw).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            name=node.targets[0].id
            if name in ("E","S","GAMMA"):
                values[name]=literal_eval(node.value)
    return values["E"],values["S"],values["GAMMA"]


def pell_reads(h,E,S,g,t):
    out=[]
    for p,_ in h["PARAMETERS"]:
        e=0
        while True:
            modulus=p**(e+1)
            z=h["power"](g,E+S*t,modulus)[1]
            residue=h["value"](z)%modulus
            if residue:
                out.append((e,residue//p**e))
                break
            e+=1
    return tuple(out)


def first(h,E,S,g,roots):
    candidates=[]
    for j in (3,4,5):
        indices=(0,1,2,j)
        mods=tuple(h["PARAMETERS"][i][1] for i in indices)
        m=prod(mods)
        assert m==lcm(*mods)
        factors=tuple((m//d)*pow(m//d,-1,d) for d in mods)
        for rr in product(*(roots[i] for i in indices)):
            t=sum(r*f for r,f in zip(rr,factors,strict=True))%m
            assert tuple(t%d for d in mods)==rr
            candidates.append((t,m,j,rr))
    assert len(candidates)==len({(a,m) for a,m,*_ in candidates})==40
    best,next_best=sorted(candidates)[:2]
    assert best==(EARLIEST,7613996739277,4,(3043,3013,92,164))
    assert next_best==(957033661221,7613996739277,3,(3975,5656,341,88))
    assert pell_reads(h,E,S,g,EARLIEST)==((1,2760),(1,70506),(1,93),(0,683),(1,12704),(0,42625))
    return next_best[0]


def meet(a,m,b,n):
    g=gcd(m,n)
    if (a-b)%g:
        return None
    u=m//g
    mod=n*u
    # Solve on the second progression, rather than on the first.
    t=((a-b)//g)*pow(n//g,-1,u)%u if u>1 else 0
    return (b+n*t)%mod,mod


def moments_table(rows):
    # Expand all six 1+y*hit factors directly. The compiled source's
    # linked-block reduction is not used in this reconstruction.
    table={(0,0,1):1}
    for row in rows:
        next_table=defaultdict(int,table)
        for (j,a,m),c in table.items():
            for coeff,b,n in row[1:]:
                cell=meet(a,m,b,n)
                if cell is not None:
                    next_table[(j+1,*cell)]-=c*coeff
        table={key:c for key,c in next_table.items() if c}
    assert max(j for j,_,_ in table)==4
    return table


def poly_query(table,lo,hi):
    moments=[0]*5
    for (j,a,m),c in table.items():
        moments[j]+=c*((hi-a)//m-(lo-1-a)//m)
    # Descending triangular inversion, independent of the alternating sum.
    hist=[0]*5
    for k in range(4,-1,-1):
        hist[k]=moments[k]-sum(comb(j,k)*hist[j] for j in range(k+1,5))
    assert all(c>=0 for c in hist) and sum(hist)==hi-lo+1
    assert all(moments[k]==sum(comb(j,k)*hist[j] for j in range(k,5)) for k in range(5))
    return hist


def pass_groups(table):
    groups=defaultdict(Counter)
    for (j,a,m),c in table.items():
        groups[m][a]+=c*(-1)**j
    return groups


def prefix_arc(terms,m,lo,hi):
    # Construct exact residue prefix sums, including negative weights.
    aa=sorted(terms)
    prefix=[0]
    for a in aa:
        prefix.append(prefix[-1]+terms[a])
    def upto(k):
        return prefix[bisect_left(aa,k)]
    n=hi-lo+1
    q,r=divmod(n,m)
    s=lo%m
    stop=s+r
    cut=min(stop,m)
    arc=upto(cut)-upto(s)+upto(max(0,stop-m))
    mass=prefix[-1]
    drift=arc-F(r*mass,m)
    upper=sum(max(v,0) for v in terms.values())
    lower=sum(max(-v,0) for v in terms.values())
    error=max(upper-F(r*mass,m),lower+F(r*mass,m)) if r else F()
    assert abs(drift)<=error
    result=q*mass+arc
    assert result==sum(c*((hi-a)//m-(lo-1-a)//m) for a,c in terms.items())
    return result,drift,error


def reference(raw):
    cases={}
    pattern=(r"caps, window, hist, exact pass error, upper bound: "
             r"(\([^)]+\)) (\([^)]+\)) (\[[^\]]+\]) (\S+) (\S+)")
    for line in raw.decode().splitlines():
        m=fullmatch(pattern,line)
        if m:
            caps,interval,hist=map(literal_eval,m.group(1,2,3))
            cases[caps,interval]=(hist,F(m[4]),F(m[5]))
    assert len(cases)==12
    return cases


def brute(E,S,g,h,caps,lo,hi):
    hist=[0]*5
    for t in range(lo,hi+1):
        v=pell_reads(h,E,S,g,t)
        hits=sum((e%2==1 and e<=k) for (e,_),k in zip(v,caps,strict=True))
        hist[hits]+=1
    return hist


def wrap_adverse(E,S,g,h,table,groups,period):
    lo,hi=period-33,period+90
    exact=poly_query(table,lo,hi)
    assert exact==brute(E,S,g,h,(1,)*6,lo,hi)==[120,4,0,0,0]
    suffix=poly_query(table,lo,period-1)
    prefix=poly_query(table,period,hi)
    assert suffix==[31,2,0,0,0] and prefix==[89,2,0,0,0]
    assert exact==[u+v for u,v in zip(suffix,prefix)]
    # This genuine negative block is in the signed zero-hit expansion.
    assert {a:c for a,c in groups[197].items() if c}=={88:-1,90:-1,164:-1,166:-1}
    assert prefix_arc(groups[197],197,lo,hi)[0]==-4
    assert prefix_arc(groups[197],197,lo,period-1)[0]==-2
    assert poly_query(table,lo,hi-1)==[120,3,0,0,0]
    assert pell_reads(h,E,S,g,hi)[4][0]==1
    broken=0
    for m,terms in groups.items():
        q,r=divmod(hi-lo+1,m)
        start=lo%m
        broken+=q*sum(terms.values())
        broken+=sum(c for a,c in terms.items() if start<=a<min(start+r,m))
    assert broken==122 and broken!=exact[0]
    print("Native wrapped window offsets (-33,90):",exact,"suffix-only",suffix)
    print("Broken per-modulus no-wrap pass counter:",broken)


def main(path,helper):
    read(helper,HELPER)
    h=run_path(str(helper))
    raw={name:read(path/name,pin) for name,pin in PINS.items()}
    E,S,g=native_params(raw["h91_first_joint_odd_veto.py"])
    terms={}
    for cap in (1,3):
        terms[cap],roots,_=h["native_rows"](E,S,g,cap)
    print("Earliest four-hit:",EARLIEST,"next parent minimum",first(h,E,S,g,roots))
    expected=reference(raw["ROOT_REPLAY.txt"])
    for caps in MODES:
        rows=[terms[k][i] for i,k in enumerate(caps)]
        table=moments_table(rows)
        groups=pass_groups(table)
        M=lcm(*(m for row in rows for _,_,m in row))
        results={}
        for (cap,interval),(hist,delta,error) in expected.items():
            if cap!=caps:
                continue
            lo,hi=interval
            assert poly_query(table,lo,hi)==hist
            actual=[prefix_arc(c,m,lo,hi) for m,c in groups.items()]
            assert sum(x[0] for x in actual)==hist[0]
            assert sum(x[1] for x in actual)==delta
            assert sum(x[2] for x in actual)==error
            if interval==(0,EARLIEST-1) and caps in ((1,)*6,(3,)*6):
                lower=-2537 if caps[0]==1 else -5770
                assert F(lower,1000)<delta<F(lower+1,1000)
            results[interval]=hist
        assert results[0,EARLIEST][-1]==1
        assert results[0,EARLIEST-1]==results[0,EARLIEST][:4]+[0]
        assert results[EARLIEST-20,EARLIEST+21]==brute(E,S,g,h,caps,EARLIEST-20,EARLIEST+21)
        # Shifted complete periods have no cyclic correction at any block.
        assert all(prefix_arc(c,m,37,36+M)[1:]==(0,0) for m,c in groups.items())
        assert poly_query(table,37,36+M)==poly_query(table,0,M-1)
        print("Caps",caps,"before first four-hit",results[0,EARLIEST-1])
        if caps==(1,)*6:
            wrap_adverse(E,S,g,h,table,groups,M)
    print("PASS: independent earliest parent, all clipped histograms and exact wrap adversary")


if __name__=="__main__":
    assert len(sys.argv)==3,"give the pinned #3196 source directory and independent Wave441.py"
    main(Path(sys.argv[1]),Path(sys.argv[2]))
