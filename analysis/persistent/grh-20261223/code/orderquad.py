"""Here: python3 -I -B -S code/orderquad.py | cmp - code/receipts/orderquad.txt"""
import sys
from pathlib import Path
from fractions import Fraction as F
from random import Random
from functools import cache
from math import gcd,lcm,prod
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dualshare import Z,O,take,phi,grid,dual
from rays import fac,ds,invI,price
from energy import multiplier
def rowcheck():
    rows=0;entries=0;tests=0;groups=0
    for q in (3,5,7,13,31,37,43,53):
        k=F(4,3) if q<=31 else O
        r0=[r for r in range(1,128,2) if max(fac(r),default=1)<q]
        cases=[(q**a,r) for a in (1,2,3) for r in r0]
        primes=[n for n in range(3,q,2) if fac(n)=={n:1}]
        for z in (F(3,4),O,F(19,16),F(3,2),F(2)):
            groups+=1
            v={p:F(p-1,p) if p<=31 else z for p in primes}
            c={p:1+v[p]/(invI(p)*(p-1-v[p])) for p in primes}
            H={p:(1+1/v[p])*(p-1)/(invI(p)*(p-1+(1/invI(p)-1)*v[p])) for p in primes}
            A={};f={}
            for Q,r in cases:
                D=Q*r
                f[D]=prod((v[p]*(1+v[p])**(i-1)for p,i in fac(r).items()),start=O)
                A[D]=k*prod(c.values())*prod(H[p]for p in fac(r))/(D*(q-1))
            for Q,r in cases:
                D=Q*r
                weights=F()
                for R,t in cases:
                    n=lcm(r,t)
                    weights+=k*f[R*t]/(Q*R*n*invI(n))
                assert 0<weights<A[D]*f[D]
                entries+=len(cases)
                rows+=1
            for l in range(8):
                t={r:F((13*r+7*l+2)%17,19) for r in r0}
                w=k*sum(x*x/price(r) for r,x in t.items())
                S=F()
                for Q,r in cases:
                    lam=k*sum(t[e]for e in ds(r))/(Q*r*invI(r))
                    S+=lam**2/A[Q*r]
                assert 0<=S<=w
                tests+=1
    print('finite rows pairs groups projected',rows,entries,groups,tests)

def quadratic(x,y,H,ratio):
    pts=[Z]
    for a,u,G,w,r in (x,y):
        pts.extend([a*min(O,u*r)/G,a*min(O,u)/G,a/G])
    def f(l):return phi(x,l)+phi(y,l)-l*H-ratio*l*l/2
    best=grid(pts,f,1)
    high=dual(x,y,H)
    amt=max(Z,x[2]*(1-x[-1])+y[2]*(1-y[-1])-H)
    assert 0<=best<=high and best<=amt*amt/(2*ratio)
    assert (best==0)==(high==0)==(amt==0)
    assert (best<high)==(high>0)
    return best
def quadcheck():
    rng=Random(20261229)
    def one(w):
        r=F(rng.randrange(1,5),4) if w else Z
        u=rng.choice([F(1,4),F(2,3),O,F(4,3),F(2),F(8)])
        G=F(rng.randrange(1,9),4)
        a=w/take(u,r) if w else F(rng.randrange(1,9),4)
        return a,u,G,w,r
    n=s=0
    for j in range(1024):
        H=F(rng.randrange(19),4)
        x=one(F(rng.randrange(5),4))
        y=one(F(rng.randrange(5),4))
        t=F(rng.randrange(1,30),8)
        z=quadratic(x,y,H,t)
        assert quadratic(x,y,H,2*t)<=z
        s+=int(z>0)
        n+=1
    print('cases nonzero two penalties',n,s,2*n)
if __name__=='__main__':
    rowcheck()
    quadcheck()
    print('PASS')
