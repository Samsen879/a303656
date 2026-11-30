from ast import literal_eval, parse
from fractions import Fraction as Q
from functools import cache
from hashlib import sha1, sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, lcm
from pathlib import Path
import os
import sys

ROOT=Path(__file__).resolve().parent


def pins():
    for row in loads((ROOT/"source-map.json").read_text())["sources"]:
        b=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
    path=ROOT/"manifest.json"
    if path.exists():
        for row in loads(path.read_text())["files"]:
            b=(ROOT/row["path"]).read_bytes()
            assert (len(b),sha256(b).hexdigest())==(row["bytes"],row["sha256"])


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def factors(n):
    out=[]
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            h=1
            while n%p==0:
                h*=p
                n//=p
            out.append((p,h))
    if n>1:
        out.append((n,n))
    return out


def order(g,p):
    r=p-1
    for q,_ in factors(r):
        while r%q==0 and pow(g,r//q,p)==1:
            r//=q
    return r


def peel():
    seeds=(7,19,31,11,71)
    rs={p:(order(9,p),order(pow(5,18,p),p)) for p in range(7,632,4) if prime(p)}
    starter=tuple(lcm(*(rs[p][i] for p in seeds)) for i in range(2))
    assert starter==(315,5)
    starter_lower=1-sum(Q(1,max(rs[p])) for p in seeds)
    assert starter_lower==Q(82,315)
    cut={p:max([p]+[q*h for r in rs[p] for q,h in factors(r)]) for p in rs if p not in seeds}
    events=[96]+sorted({n for n in cut.values() if 96<n<=631})
    assert len(events)==24 and any(not prime(n) for n in events[1:])

    @cache
    def periods(remaining):
        return tuple(lcm(starter[i],*(rs[p][i] for p in remaining)) for i in range(2))

    def capacity(S,B):
        axes=periods(tuple(p for p in S if p not in B))
        return sum(Q(1,max(r//gcd(r,n) for r,n in zip(rs[p],axes))) for p in B)

    def layers(S):
        rows={}
        for p in S:
            for i,r in enumerate(rs[p]):
                for q,h in factors(r):
                    w=q
                    while w<=h:
                        if starter[i]%w:
                            rows.setdefault((i,w),set()).add(p)
                        w*=q
        return sorted({tuple(sorted(x)) for x in rows.values()})

    @cache
    def options(S):
        U={frozenset()}
        for readers in layers(S):
            U |= {B.union(readers) for B in U}
        U.discard(frozenset())
        return sorted((capacity(S,B),tuple(sorted(B))) for B in U)

    def run(S,alternative=False):
        out=[]
        while S:
            good=[(d,b) for d,b in options(S) if d<=Q(1,2)]
            if not good:
                return S,out
            d,b=good[-1] if alternative else good[0]
            out.append([list(b),str(d)])
            S=tuple(p for p in S if p not in b)
        return S,out

    starts={Y:tuple(p for p in sorted(cut) if cut[p]<=Y) for Y in events}
    for Y in events[:-1]:
        assert not run(starts[Y])[0]
    S=starts[631]
    K,history=run(S)
    Kalt,alt=run(S,True)
    assert K==Kalt==(43,127,211,631) and len(S)==28
    assert len(layers(S))==13
    all_core=[]
    for mask in range(1,16):
        B=tuple(p for i,p in enumerate(K) if (mask>>i)&1)
        d=capacity(K,B)
        assert d==(Q(4,7) if B==K else len(B))
        all_core.append([list(B),str(d)])
    floor=Q(3,7)
    for _,d in history:
        floor*=1-Q(d)
    assert floor==Q(1572864,96673577)
    assert (starter_lower*floor)**10*631**9>1
    v=[5*i for i in range(7)]
    read=lambda y,p:(1+pow(5,5+18*y,p))%p
    assert all(read(y,p)!=3 for p in seeds for y in v)
    targets=[read(v[i],p) for i,p in enumerate(K)]
    live=[y for y in v if all(read(y,p)!=t for p,t in zip(K,targets))]
    assert targets==[30,55,124,22] and live==[20,25,30]
    print("1237 exact event scan, two legal orders, all 15 core subsets, starter",starter_lower,"relative floor",floor,flush=True)
    return {"events":events,"orders_at_631":{p:list(rs[p]) for p in S},
            "seed_orders":{p:list(rs[p]) for p in seeds},"starter_lower":str(starter_lower),
            "default_half_steps":history,"alternative_half_steps":alt,
            "terminal_core":list(K),"terminal_subsets":all_core,"core_floor_relative_to_seed":str(floor),
            "all_phases_core_floor":str(starter_lower*floor),"countercontrol_targets":targets,
            "live_v":live}


def pell():
    D,d=2396217167350200,2662463519278
    K,H=23598564032,80834627480
    a,b=1339,1522139
    j=(4+a*((465130-4)*pow(a,-1,b)%b))%(a*b)
    n,T=K+H*j,H*a*b
    assert (j,n,T)==(1135980824,91826586756062007552,164752620771587045080)
    N=lcm(84,103**2,2467**2,4259**2,163**2,1459)
    mod=30*N
    s=isqrt(d)
    numerator=(1,0)
    denominator=(0,1)
    A=s
    P,Q0=0,1
    states=set()
    while True:
        numerator=((A*numerator[0]+numerator[1])%mod,numerator[0])
        denominator=((A*denominator[0]+denominator[1])%mod,denominator[0])
        P=Q0*A-P
        Q1,rem=divmod(d-P*P,Q0)
        assert rem==0
        Q0=Q1
        A=(s+P)//Q0
        assert (P,Q0) not in states
        states.add((P,Q0))
        if (P,Q0)==(s,1):
            break
    assert len(states)==150878
    X,Y=numerator[0],denominator[0]
    # Cubing by the norm-one recurrence, independently of ring powering.
    assert (X*X-d*Y*Y)%mod==1
    x=(4*X**3-3*X)%mod
    y=((4*X*X-1)*Y)%mod
    assert y%30==0
    B=y//30

    def power(k,q,U=x,V=B,C=D):
        # Matrix power via left-to-right recurrence of trace and coordinate pair.
        u,v=1,0
        for bit in bin(k)[2:]:
            u,v=(2*u*u-1)%q,(2*u*v)%q
            if bit=="1":
                u,v=(U*u+C*V*v)%q,(U*v+V*u)%q
        return u,v

    def t(k,q,U=x,V=B,C=D):
        y,w=power(k,q,U,V,C)
        z=2*y*w%q
        return (500*z**4+180*z*z)%q

    assert power(T,84)==(1,0) and power(n,84)[1]==0
    source=parse((ROOT/"inputs/verify_nine.py").read_text())
    rows=next(literal_eval(s.value) for s in source.body if
              any(getattr(x,"id",None)=="ROWS" for x in getattr(s,"targets",[])))
    gates=[]
    for p,c,e,unit in ((103,1,34,63),(2467,1,32,978),(4259,2,73,4017),(163,2,9,133)):
        assert prime(p) and p%4==3 and 0<unit<p
        q=p*p
        assert power(4*T,q)==(1,0)
        period=next(k for k in (1,2,4) if power(k*T,q)==(1,0))
        res=[(c*t(n+k*T,q)+e)%q for k in range(4)]
        assert res==[p*unit]*4
        orig=None
        if p!=103:
            _,_,_,k,_=next(r for r in rows if r[:3]==(c,e,p))
            orig=(c*t(k,q,39480499,2496966,250)+e)%q
            assert orig==p*unit
        gates.append({"p":p,"c":c,"offset":e,"power_cycle_length":period,
                      "all_four_residues":res,"old_H91_residue":orig})
    assert (t(K,103)+34)%103==51
    yy,ww=power(K+4*H,103)
    assert (2*yy*ww)**2%103==25
    p=1459
    roots=[z for z in range(p) if (500*z*z+180*z+34)%p==0]
    assert roots==[4,54] and power(4*H*73,p)==(1,0)
    def trace(S):
        a,b=2,S
        for _ in range(73):
            a,b=b,(S*b-a)%p
        return a
    orbit_trace=2*power(4*K*73,p)[0]%p
    alternatives=[trace((2+4*D*z)%p) for z in roots]
    assert orbit_trace==1292 and alternatives==[1293,167]
    print("1236 all sixteen residue checks passed; exact periods",[(z["p"],z["power_cycle_length"]) for z in gates],flush=True)
    return {"n":n,"T":T,"coprime_N":lcm(84,103**2,2467**2,4259**2,163**2),
            "gates":gates,"1459":{"Z_squared_roots":roots,"old_orbit_trace":orbit_trace,"candidate_traces":alternatives}}


def balls():
    wd=ROOT/"sources/1233"
    source=parse((wd/"verify.py").read_text())
    table=next(literal_eval(s.value) for s in source.body if
              any(getattr(x,"id",None)=="data" for x in getattr(s,"targets",[])))
    os.chdir(wd)
    ns={}
    argv=sys.argv[:]
    try:
        src=Path("p16.py").read_text().split("\ndef out(",1)[0]
        exec(compile(src,"<raw evaluators only>","exec"),ns)
    finally:
        sys.argv=argv
        os.chdir(ROOT)
    p=11
    M=p**17
    valraw=ns["raw"]
    base_equations=ns["original"]
    other=ns["F"]
    def raw(v):
        f,x=valraw((1,47,9,0),v,17)
        ff=tuple(base_equations(x,M))
        assert ff==other(x,M)
        assert tuple(ff[i] for i in (14,15,28,29,30,31))==f
        return x,ff
    def prefix(v):
        return tuple(c%p**4 for c in v)
    def xprefix(x):
        return tuple(x[i]%p**6 for i in (27,28,29,30,31))
    corners={prefix(v) for v in ns["A"]}
    xcorners={xprefix(raw(v)[0]) for v in ns["A"]}
    seen,seenx=set(),set()
    ledger=[]
    tests=0
    for k,line in enumerate(table.strip().splitlines()):
        i,j,l,*v=map(int,line.split())
        al,be=(8*i+7*j+6*l)%p,(5*j+l)%p
        X,Y=(al-5)%p,(5*(al-5)+3*(be-7))%p
        x,f=raw(v)
        K,kx=prefix(v),xprefix(x)
        assert K not in seen|corners and kx not in seenx|xcorners
        seen.add(K)
        seenx.add(kx)
        assert not any(c%p**16 for c in f)
        if (i,j,l)==(27,22,9) or k in (1,20-1):
            # All g once and a second lifted representative with mixed tangential coordinates.
            for g in range(p):
                for b,c in ((0,0),(g*g+1,3*g+2)):
                    a=g-b-2*c
                    z=(-a+6*b+3*c,a,b,c,0)
                    w=tuple(t+p**4*s for t,s in zip(v,z))
                    _,f=raw(w)
                    U,V=divmod((f[29]-7*p*f[28])%M,p**16)
                    assert V==0 and f[28]%p**14==0
                    P,Q=(4*g*g+(8*X+6*Y)*g)%p,(6*g*g+(9*X+3*Y)*g+2*X*X+10*Y*Y)%p
                    assert (f[28]//p**14%p,U)==(P,Q)
                    assert P or Q
                    tests+=1
        ledger.append({"q":[i,j,l],"al_be":[al,be],"X_Y":[X,Y],"v_mod_p4":K,
                       "raw_free_x_mod_p6":kx,"p16_x_sha256":sha256(repr(tuple(c%p**16 for c in x)).encode()).hexdigest()})
    assert len(seen)==len(seenx)==23
    assert len({tuple(r["X_Y"]) for r in ledger[:20]})==20
    group=[r for r in ledger if r["q"]==[27,22,9]]
    assert len(group)==4 and all(r["al_be"]==[6,9] for r in group)
    assert tests==132
    print("1233 23 distinct v and raw x prefixes; 23 p16 roots; six balls / 132 raw projection checks",flush=True)
    return {"balls":ledger,"tested_projection_count":tests,"four_same_address":[r["v_mod_p4"] for r in group]}


if __name__=="__main__":
    pins()
    report={"1237":peel(),"1236":pell(),"1233":balls()}
    p=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        p.write_text(dumps(report,indent=2)+"\n")
    elif p.exists():
        assert loads(dumps(report))==loads(p.read_text())
