# python3 -I -B -S code/label_basis.py
"""Rational labels, interpolation over Z_(p), and split places."""
from fractions import Fraction as F
from math import gcd,lcm,comb,prod,log
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
C=Counter()
def labels():
    for p in fk.inert_primes(7,200000):
        d=lcm(*fk.periods(p))
        if max(fac(d),default=1)>5 or d<15:continue
        for m in divisors(d):
            if m==1:continue
            t=min((d//m)//max([1]+[h for h in divisors(d//m) if h%l]) for l in fac(m))
            if t<2:continue
            assert all(l**fac(d//m).get(l,0)>=t for l in fac(m))
            for a in range(-4,5):
                for b in range(1,6):
                    if gcd(a,b)!=1:continue
                    for f in divisors(d):
                        if f>=min(t,20):continue
                        # Solve bn=a+j*d/f mod d for every primitive twist.
                        for j in range(f):
                            if gcd(j,f)>1:continue
                            rhs=a+j*(d//f)
                            g=gcd(b,d)
                            if rhs%g:continue
                            for i in range(g):
                                n=(rhs//g*pow(b//g,-1,d//g))%(d//g)+i*(d//g)
                                assert gcd(b,m)==1 and n%m==a*pow(b,-1,m)%m
                                assert d//gcd(b*n-a,d)==f
                                C['anchors']+=1
                                C['twists']+=f>1
                                if f*(abs(a)+3*b)<d:
                                    assert all(((n-h)%d==0)==(a==b*h and f==1)
                                               for h in range(-3,4))
                                    C['pulses']+=1
            s=2
            for j in range(min(d,130)):
                assert j%m-(j-1)%m==1-m*(j%m==0)
                assert (pow(s,j%m,p)-s*pow(s,(j-1)%m,p))%p==((1-pow(s,m,p))*(j%m==0))%p
                C['jumps']+=1
def lagrange(xs):
    n=len(xs)
    H=[]
    for i,x in enumerate(xs):
        h=[F(1)]
        for j,y in enumerate(xs):
            if i==j:continue
            h=[(u-y*v)/(x-y) for u,v in zip([0]+h,h+[0])]
        for j,y in enumerate(xs):
            assert sum(a*y**l for l,a in enumerate(h))==(i==j)
        H.append(h)
    return lcm(*(x.denominator for h in H for x in h))
def interpolation():
    T=[(F(9)**i,F(25)**i) for i in range(-2,3)]
    T.extend([(F(-3),F(5)),(F(3),F(5)),(F(3),F(-5))])
    n=len(T)
    ds=[]
    for s in range(1+n*n):
        xs=[x+s*y for x,y in T]
        if len(set(xs))<n:continue
        ds.append((s,lagrange(xs)))
    C["lifts"]=len(ds)
    cm=gcd(*(d for s,d in ds))
    assert cm%8==0
    for p in fk.inert_primes(7,1600):
        if p<=n*n:continue
        S={(int(x%p) if x.denominator==1 else x.numerator*pow(x.denominator,-1,p)%p,
            y.numerator*pow(y.denominator,-1,p)%p) for x,y in T}
        if len(S)<n:continue
        assert cm%p and any(d%p for s,d in ds)
        C['badChoice']+=any(d%p==0 for s,d in ds)
        C['unit']+=1
        for i in range(6):
            w=(pow(9,i,p),pow(25,i,p))
            if w in S:continue
            assert any(all((w[0]-x+s*(w[1]-y))%p for x,y in S) for s in range(1+n))
            C["probe"]+=1
def scale():
    for K in (10**8,10**12,10**30,10**61):
        r=198*log(2)+126*log(K)
        assert 160*r<.005*K and 32*r<.001*K
        assert 10*r<.001*K and 4*r+log(16)<.001*K
        C['scales']+=1
labels()
interpolation()
scale()
assert C['badChoice']>0 and C['twists']>0
print(sorted(C.items()))
