#!/usr/bin/env python3
"""Independent complete-period histograms using a conditional CRT census."""
from ast import Assign,Name,literal_eval,parse
from collections import Counter,defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,lcm,prod
from pathlib import Path
from runpy import run_path
import sys

PINS={
    "PROOF.md":"a269382c21f94e930624f83cfd4854d6ae71aff9533b561efb19e189de29fd6b",
    "h91_first_joint_odd_veto.py":"d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c",
    "h91_private_digits_hit_histogram.py":"5955226c54e8aa62b018dfb5e75b0a3442a39d370e9d1327f3b0b834adc82042",
}
HELPER="0f086bb28d03ecc68e301f40280bd433eea888107f9b22a2db7f00c61f4e5560"
REFERENCE="19b724270c280f5d8bd2a0ba72e5a0ba2c82320fd9511f324a89fa623dddf500"


def read(path,digest):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==digest,path
    return raw


def inputs(path):
    raw={n:read(path/n,h) for n,h in PINS.items()}
    values={}
    for stmt in parse(raw["h91_first_joint_odd_veto.py"]).body:
        if isinstance(stmt,Assign) and isinstance(stmt.targets[0],Name):
            name=stmt.targets[0].id
            if name in {"E","S","GAMMA"}:
                values[name]=literal_eval(stmt.value)
    return values["E"],values["S"],values["GAMMA"]


def join(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n)


def private_period(rows,factor):
    read_by=defaultdict(list)
    for i,row in enumerate(rows):
        for p,e in factor(lcm(*(m for _,_,m in row))).items():
            read_by[p].append((e,i))
    shared={}
    private=[1]*len(rows)
    ambient=1
    for p,readers in read_by.items():
        readers.sort(reverse=True)
        high,i=readers[0]
        low=readers[1][0] if len(readers)>1 else 1
        ambient*=high
        private[i]*=high//low
        if low>1:
            shared[p]=low
    assert prod(shared.values())*prod(private)==ambient
    return ambient,shared,private


def census(rows,factor):
    M,shared,private=private_period(rows,factor)
    assert shared=={10079:10079,197:197}
    S=prod(shared.values())
    atoms,accum=[],[]
    for row,period in zip(rows,private,strict=True):
        collapsed=defaultdict(int)
        for c,a,m in row:
            g=gcd(m,S)
            n=m//g
            assert period%n==0
            collapsed[a%g,g]+=c*(period//n)
        accum.append([(c,a,g) for (a,g),c in collapsed.items() if c])
    assert list(map(len,accum))==[3,3,1,3,3,2]
    for p in (10079,197):
        roots={a for row in accum for c,a,g in row if g==p}
        rest=next(a for a in range(p) if a not in roots)
        atoms.append([(a,1) for a in sorted(roots)]+[(rest,p-len(roots))])
    assert list(map(len,atoms))==[5,6]
    patterns=Counter()
    for a,weight_a in atoms[0]:
        for b,weight_b in atoms[1]:
            s=join(a,10079,b,197)
            passes=[sum(c for c,a,g in row if s%g==a) for row in accum]
            assert all(0<=x<=p for x,p in zip(passes,private))
            for hits in range(64):
                ways=prod((p-x if hits&(1<<i) else x)
                          for i,(x,p) in enumerate(zip(passes,private)))
                if ways:
                    patterns[hits]+=weight_a*weight_b*ways
    assert sum(patterns.values())==M
    return M,patterns


def formula(caps,parameters,roots):
    u,v,w,a,b,c=[F(len(row),d)*sum(F(p-1,p**e) for e in range(1,cap+1,2))
                 for (p,d),row,cap in zip(parameters,roots,caps,strict=True)]
    scale=F(2,5039)
    # Exact intersection conditional on a 161263 hit: its two tame
    # 10079 classes cannot be either zero-lift digit of row 10079.
    joint=scale*v
    pair={0:1-u-v+joint,1:u-joint,2:v-joint,3:joint}
    singleton={0:1-w,4:w}
    clique={0:1-a-b-c,8:a,16:b,32:c}
    assert all(m>0 for d in (pair,singleton,clique) for m in d.values())
    return {i|j|k:x*y*z for i,x in pair.items()
            for j,y in singleton.items() for k,z in clique.items()}


def valuations(h,E,S,g,t):
    v=[]
    for p,_ in h["PARAMETERS"]:
        e=0
        while True:
            z=h["power"](g,E+S*t,p**(e+1))[1]
            if h["value"](z)%p**(e+1):
                break
            e+=1
        v.append(e)
    return tuple(v)


def adverse(h,E,S,g,rows,M):
    # Forgetting the native second reader gives a wrong six-row count.
    masses=[F(len(r),d)*F(p-1,p)
            for (p,d),r in zip(h["PARAMETERS"],h["EXPECTED_ROOTS"],strict=True)]
    u,v,w,a,b,c=masses
    expected=F(2,5039)*v
    independent=u*v
    loss=M*(expected-independent)*(1-w)*(1-a-b-c)
    assert loss==F(5743251222436876067128637064,10079)>0

    # Same sequence of shared digits, different clipped-window histograms.
    # Force the native 3547 shell at t=88 into its own lifted child.
    p,d=h["PARAMETERS"][3]
    child=next(a for c,a,m in rows[3] if m==p*d and a%d==88)
    shared=197*10079
    assert child%d==88
    tp=88+shared*(((child-88)//d)*pow(shared//d,-1,p)%p)
    assert tp==1465345582 and (tp-88)%shared==0
    a,b=([valuations(h,E,S,g,t) for t in range(base,base+4)]
         for base in (88,tp))
    assert a[0]==(0,0,0,1,0,0) and b[0]==(0,0,0,2,0,0)
    ca,cb=(Counter(sum(e==1 for e in row) for row in rows) for rows in (a,b))
    assert ca=={0:2,1:2} and cb=={0:3,1:1}

    # Finite auxiliary check: with off-example readers A=3,B=2 at p=3
    # the two actual exclusions below are disjoint. Conditionally
    # integrating on just one shared digit invents positive overlap.
    second_depth=[1+(t%27==0)+(t%9==3) for t in range(27)]
    assert second_depth.count(3)==0 and second_depth.count(2)==4
    naive_overlap_with_B1=9*F(1,9)*F(1,3)
    assert naive_overlap_with_B1==F(1,3)
    return loss,(88,tp),ca,cb


def main(path,helper):
    read(helper,HELPER)
    h=run_path(str(helper))
    E,S,g=inputs(path)
    assert valuations(h,E,S,g,5827041445994061471712285)==(1,1,1,1,0,0)
    terms={j:h["native_rows"](E,S,g,j)[0] for j in (1,3,5)}
    expected_caps=((1,)*6,(3,)*6,(1,3,1,3,1,3))
    lines=[x for x in read(path/"ROOT_REPLAY.txt",REFERENCE).decode().splitlines()
           if x.startswith("caps,")]
    from ast import literal_eval
    expected={}
    for cap,line in zip(expected_caps,lines,strict=True):
        first,tail=line.split(") ",1)
        assert literal_eval(first.split(": ",1)[1]+")")==cap
        period,counts=tail.split(" ",1)
        expected[cap]=(int(period),literal_eval(counts))
    for caps in (*expected_caps,(5,1,3,1,5,3)):
        rows=[terms[c][i] for i,c in enumerate(caps)]
        M,actual=census(rows,h["factor"])
        norm=formula(caps,h["PARAMETERS"],h["EXPECTED_ROOTS"])
        assert len(actual)==len(norm)==32
        assert {mask:F(n,M) for mask,n in actual.items()}==norm
        hist=[sum(n for mask,n in actual.items() if mask.bit_count()==k) for k in range(5)]
        assert sum(hist)==M and all(k.bit_count()<=4 for k in actual)
        if caps in expected:
            assert (M,hist)==expected[caps]
        print("caps",caps,"patterns",len(actual),"four-hit count",hist[4])
    M=expected[(1,)*6][0]
    loss,bases,first,second=adverse(h,E,S,g,terms[1],M)
    print("False independent pass-count error:",loss)
    print("Same shared trace, clipped histograms:",bases,dict(sorted(first.items())),dict(sorted(second.items())))
    print("PASS: exact mixed caps, 32 patterns, native four-hit witness and failure controls")


if __name__=="__main__":
    assert len(sys.argv)==3,"give the pinned source directory and independent Wave441.py"
    main(Path(sys.argv[1]),Path(sys.argv[2]))
