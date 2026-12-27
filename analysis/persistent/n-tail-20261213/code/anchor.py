#!/usr/bin/env python3
"""Here: python3 -I -B code/anchor.py .work/anchor .work/old code/receipts/whole10.txt code/receipts/ex400.txt code/receipts/anchor2b.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
import json
from math import ceil,gcd,isqrt,lcm,prod
from pathlib import Path
import subprocess,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fee,fac,strip,band,fk,delta,multiplier,inflation
from ordinary_check import actual,kappa,sq,show

weights=[F(128),F(16),F(3),F(7,4),F(5,4),F(17,16)]
base=[F(z,10**6) for z in (533851,573623,203493,157940,40397,8594)]
safety=sum(z*x*x/(z-1) for z,x in zip(weights,base))
limit=F(29,125)

@cache
def I(r):
    return prod((F(4,3) if p<=31 else F(5,4) for p in fac(r)),start=F(1))


def axes(x):
    n=max(j for j in (x.h,x.g) if j%x.L==0)
    mask=tuple(i for i,a in enumerate([x.h,x.g]) if a==n)
    return n,n//x.L,mask


def num(x,upper):
    n,m,mask=axes(x)
    t=n<<88
    a=isqrt(t//x.H)
    assert a*a*x.H<=t<(a+1)*(a+1)*x.H
    v=(a+(upper and a*a*x.H<t))*I(x.r)/I(m)/len(mask)
    return F(ceil(v) if upper else int(v),1<<44)


def rnd(x,k,upper):
    v=x*2**k
    return F(ceil(v) if upper else int(v),2**k)


@cache
def row(q,m,upper):
    pl=fk.primes_upto(q-1)[1:]
    v=F(1)
    for p in pl:
        v=rnd(v*(1+I(p)/(p-1)),48,upper)
    for p,t in sorted(fac(m).items()):
        v=rnd(v*I(p)*F(t+1+F(1,p-1),p**t)/(1+I(p)/(p-1)),48,upper)
    return v


def simulate(cells,upper):
    m1=Counter()
    d=Counter()
    stats=Counter()
    for x in cells:
        n,m,mask=axes(x)
        w=num(x,upper)
        stats[n]+=1
        for i in mask:m1[i,n]+=w
    for n in stats:
        q=max(fac(n)); m=strip(n,q);L=n//m
        t=rnd(m1[0,n]**2+m1[1,n]**2,54,upper)
        d[band(q)]+=rnd(2*kappa(q)*row(q,m,upper)*t/((q-1)*L),62,upper)
    return d


def parse(out):
    header,*lines=out.splitlines()
    lo,hi,n,t,v,w,u=map(int,header.split()[1:])
    assert (t,v,w,u)==(44,48,54,62)
    bands=[tuple(map(int,x.split()[1:])) for x in lines]
    assert [r[0] for r in bands]==list(range(6))
    assert sum(r[1] for r in bands)==n
    for k,p,q,g,d,m,s,a,b in bands:
        assert 0<=q<=g<=p and 0<=s<=p and 0<=d<=min(g,p-g) and 0<=m<=p and 0<=a<=b
    return lo,hi,n,bands


def window(program,lo,hi):
    a,b,n,bands=parse(subprocess.check_output([program,str(lo),str(hi)],text=True))
    cells=[Cell(*fk.periods(p)) for p in fk.inert_primes(7,hi) if p>lo]
    assert (a,b,n)==(lo,hi,len(cells))
    lower=simulate(cells,False);upper=simulate(cells,True)
    for k,p,q,g,d,m,s,a,b in bands:
        group=[x for x in cells if band(x.ell)==k]
        t=Counter(axes(x)[0] for x in group)
        assert (p,q,g,d,m,s)==(len(group),len({x.ell for x in group}),len(t),sum(v>1 for v in t.values()),max(t.values(),default=0),sum(x.h==x.g for x in group))
        assert (lower[k]*2**62,upper[k]*2**62)==(a,b)
    print("axis brackets PASS",lo,hi,n)


def pair_test(cells):
    # Rational upper endpoints throughout, compare with (9) on each axis separately.
    U=defaultdict(F)
    R=defaultdict(F)
    E=defaultdict(F)
    X=defaultdict(F)
    for x in cells:
        q=x.ell
        n,m,mask=axes(x)
        for i in mask:
            U[q,i,m]+=num(x,True)/x.L
            R[q,i,n]+=num(x,True)
        for y in cells:
            if q!=y.ell:continue
            z,u,ym=axes(y)
            for i in set(mask)&set(ym):
                t=lcm(x.r,y.r)
                B=fee(x,y)*kappa(q)*I(t)/(multiplier(q)*inflation(t)*len(mask)*len(ym))
                joint=lcm(m,u)
                C=kappa(q)*num(x,True)*num(y,True)*I(joint)/(joint*x.L*y.L)
                assert B<=C
                E[q,i]+=C
    J=defaultdict(F)
    for (q,i,m),v in U.items():
        X[q,i]+=kappa(q)*row(q,m,True)*v*v
        for (r,j,w),t in U.items():
            if (q,i)==(r,j):J[q,i]+=kappa(q)*I(lcm(m,w))*v*t/lcm(m,w)
    Z=defaultdict(F)
    for (q,i,n),v in R.items():
        m=strip(n,q)
        Z[q,i]+=kappa(q)*row(q,m,True)*v*v/((q-1)*(n//m))
    assert E==J and all(E[key]<=X[key]<=Z[key] for key in E)
    print("per-axis pair, Schur, powers PASS",len(cells),len(E))


def old_inputs(old,whole,window):
    a=actual(window,10**7,4*10**8,10336320,5499549927)
    o=actual(whole,3,10**7,332397,26696714)
    r=json.loads((Path(old)/"refined_cap.json").read_bytes())["round_data"]
    assert all(str(q) in r for q in fk.primes_upto(997) if q>=3)
    for c in range(4):
        b=[F(0)]*4+o[4:]
        for q in fk.primes_upto(997)[1:]:
            psi=r[str(q)]['psi']
            b[band(q)]+=kappa(q)*min(F(psi[x][c]) for x in ['split','quarter'])
        t=[sq(x)+sq(y) for x,y in zip(a,b)]
        assert all(x<y for x,y in zip(t,base))
        print("class",c,*[show(v) for v in t],show(sum(x*x for x in t)))
    assert safety+limit<1
    print("safety, total",show(safety),show(safety+limit))


def result(path):
    lo,hi,n,bands=parse(Path(path).read_text())
    print("inclusive hi",lo,hi,n)
    lower=upper=real=F(0)
    for k,p,q,g,d,m,s,a,b in bands:
        U=F(b,2**62)
        lower+=weights[k]*F(a,2**62)
        upper+=weights[k]*U
        real+=(base[k]+sq(U))**2
        print(k,p,q,g,d,m,s,show(U,15),show(weights[k]*U,15))
    print("weighted",int(lower*10**15),ceil(upper*10**15),"direct",show(real),"linear",show(safety+upper))
    return upper


if __name__=="__main__":
    assert __debug__
    old_inputs(*sys.argv[2:5])
    for lo,hi in [(3,7),(3,500),(3,5000),(100,3700),(50000,55000)]:
        window(sys.argv[1],lo,hi)
    for hi in (400,1500):
        pair_test([Cell(*fk.periods(p)) for p in fk.inert_primes(7,hi)])
    pair_test([Cell(h,g) for h,g in [(15,9),(9,15),(3,5),(5,3),(5,5),(25,25),(15,9),(15,15),(15,45),(45,75),(75,45),(35,21),(35,63),(63,63),(21,35),(21,35)]])
    for path in sys.argv[5:]:result(path)
