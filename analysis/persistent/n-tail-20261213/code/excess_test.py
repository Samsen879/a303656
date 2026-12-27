#!/usr/bin/env python3
"""Here: python3 -I -B code/excess_test.py code/receipts/native200.csv .work/excess code/receipts/res1000.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd,lcm,prod
from subprocess import check_output
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from native_check import read
from energy import Cell,fac,fk,divisors,subset_products,strip
from ordinary_check import kappa,sq,show

def iq(q):return F(4,3) if q<=31 else F(5,4)
@cache
def I(d):return prod(iq(p) for p in fac(d))
@cache
def b(d):return sum(F(s*d//j,1)/I(d//j) for j,s in subset_products(d))

def e(A):
    rows=defaultdict(Counter)
    for D,v in A.items():
        q=max(fac(D))
        r=strip(D,q)
        rows[q][r]+=F(v*r,D)
    E=X=F(0)
    for q,y in rows.items():
        d=defaultdict(F)
        p=F(0)
        for r,w in y.items():
            for u in divisors(r):
                d[u]+=F(w,r)*I(r)
            p+=sum(w*t*I(lcm(r,s))/lcm(r,s) for s,t in y.items())
        assert p==sum(b(j)*w*w for j,w in d.items())
        E+=kappa(q)*p
        if not p:continue
        assert q<3000
        c=prod(1+iq(i)/(i-1) for i in range(3,q,2) if len(fac(i))==1 and i in fac(i))
        S=F(0)
        for r,w in y.items():
            z=prod(iq(u)*((a+1)*(u-1)+1)/(u**a*(u-1+iq(u))) for u,a in fac(r).items())
            assert c*z>=sum(F(1,lcm(r,s))*I(lcm(r,s)) for s in y)
            S+=w*w*c*z
        assert S>=p
        X+=kappa(q)*S
    return E,X

def test(panel,base):
    A=Counter()
    for x in panel:
        assert x.D%x.H==0
        A[x.D]+=x.D//x.H
    U=Counter({D:1 for D in A if D>base and gcd(2*D+1,15)==1})
    R=A-U
    h=F(0)
    for x in panel:
        for y in panel:
            if x.ell!=y.ell:continue
            u,v=gcd(x.m,y.m),gcd(x.n,y.n)
            cost=min(F(u*v,x.H*y.H),F(1,x.H*max(y.h//u,y.g//v)),F(1,y.H*max(x.h//u,x.g//v)))
            if x==y:assert cost==F(1,x.H*x.L)
            assert cost<=F(gcd(x.r,y.r),x.H*y.H)
            h+=kappa(x.ell)*I(lcm(x.r,y.r))*cost
    E,X=e(A)
    Eu,_=e(U)
    Er,Xr=e(R)
    assert h<=E<=X
    assert E<=Eu+Er or (E-Eu-Er)**2<=4*Eu*Er
    print("panel",len(panel),"base",base,"U count",len(U),"R count",len(R),
          "true",show(h),"E",show(E),"E(R)",show(Er),"X(R)",show(Xr))
    return Er,Xr

def main(path):
    for hi in [50,500,3000]:
        cells=[Cell(*fk.periods(p)) for p in range(7,hi+1,4) if fk.is_inert(p)]
        test(cells,hi//10)
    test([Cell(h,g) for h,g in [(15,9),(45,25),(75,27),(135,135),(45,45),(5,9),(45,45),(3,9),(5,25),(35,3),(21,5),(5,7)]],8)
    cells=[v[0] for p,v in read(path,200001).items() if p>400000000 and p%4==3]
    assert len(cells)==2
    er,xr=test(cells,200000000)
    print("norms",show(sq(er)),show(sq(xr)))

def radical(n,k,towards_up):
    # Independent dyadic bracket by bisection.
    m=1<<76
    x=n*m**k
    a,b=0,1
    while b**k<x:b*=2
    while a+1<b:
        j=(a+b)//2
        if j**k<x:a=j
        else:b=j
    return F(b if towards_up or b**k==x else a,m)

def cost(x,p,U):
    w=min(F(1,x.H),F(1,p)+radical(p,2,U)/(x.h*x.g))
    if x.h*x.g>=300**3:
        w=min(w,F(41,20)/radical(x.h*x.g,3,not U)**2+F(4,p))
    return min(F(x.D,x.H),max(F(1),x.D*radical(w/x.H,2,U)))

def load(s):
    lines=s.splitlines()
    lo,hi,n,full,count,g=map(int,lines[0].split()[1:])
    assert g==2**58 and len(lines)==7
    t=[0,0,0]
    for i,row in enumerate(lines[1:]):
        k,*v=map(int,row.split()[1:])
        assert k==i and 0<=v[0]<=v[1] and v[2]>=0
        for j,a in enumerate(v):t[j]+=a
    return lo,hi,n,full,count,[F(z,g) for z in t]

def small(exe,lo,hi):
    a,h,n,full,count,values=load(check_output([exe,str(lo),str(hi)],text=True))
    ps=fk.inert_primes(lo+1,hi)
    assert (lo,hi,len(ps))==(a,h,n)
    x=[(p,Cell(*fk.periods(p))) for p in ps]
    assert full==sum(v.H==(p-1)//2 for p,v in x)
    for up in [False,True]:
        R=Counter()
        for p,v in x:R[v.D]+=cost(v,p,up)
        U=Counter({d:1 for d in R if d>lo//2 and gcd(2*d+1,15)==1})
        R-=U
        E,X=e(R)
        assert values[0]<=E<=values[1] and values[2]<=X
        assert len(R)<=count
    print("bracket",lo,hi,n,full,count,"PASS")

if __name__=="__main__":
    _,native,exe,big=sys.argv
    main(native)
    for a,bnd in [(4,200),(4,3000),(100,4000),(2000,5000)]:small(exe,a,bnd)
    lo,hi,n,full,count,(a,bnd,c)=load(Path(big).read_text())
    assert (lo,hi,n,full,count)==(400000000,1000000000,14755324,13374339,1379528)
    assert F(112117968,10**12)<a<=bnd<F(112157039,10**12)
    assert c>F(17999,10**6)
    assert sq(bnd)<F(10591,10**6)
    assert (sq(F(931578920450065,10**15))+sq(bnd))**2 < F(9522,10000)
    assert sq(F(931578920450065,10**15))+sq(bnd)+F(2422,10**5)<1
    print("full",a,bnd,c)
