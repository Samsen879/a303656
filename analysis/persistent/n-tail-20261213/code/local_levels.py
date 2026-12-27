# python3 -I -B -S code/local_levels.py
"""Saturated local kernels by valuation-pivoted elimination, on/off level sets."""
from fractions import Fraction as F
from collections import Counter
from random import Random
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from math import lcm,gcd
R=Random(757);C=Counter()
def vp(x,p):
    if not x:return 10**8
    u,v=x.numerator,x.denominator;r=0
    while u%p==0:r+=1;u//=p
    while v%p==0:r-=1;v//=p
    return r
def mons(t):return [(j-i,i) for j in range(t+1) for i in range(j+1)]
def val(pt,T):
    x,y=pt
    return [x**i*y**j for i,j in mons(T)]
def elimin(P,T,p):
    n=len(P); A=[list(map(F,val(pt,T))) for pt in P];m=len(A[0])
    U=[[F(i==j) for j in range(n)] for i in range(n)]
    E=0;piv=[]
    for i in range(n):
        k,r,s=min((vp(A[r][s],p),r,s) for r in range(i,n) for s in range(m))
        assert k<10**8
        E+=k;piv.append(s)
        A[i],A[r]=A[r],A[i];U[i],U[r]=U[r],U[i]
        t=A[i][s];U[i]=[x/t for x in U[i]];A[i]=[x/t for x in A[i]]
        for l in range(n):
            if i==l or A[l][s]==0:continue
            t=A[l][s]
            U[l]=[x-t*y for x,y in zip(U[l],U[i])]
            A[l]=[x-t*y for x,y in zip(A[l],A[i])]
    assert all(vp(x,p)>=0 for r in A for x in r)
    mi=[-min(vp(row[j],p) for row in U) for j in range(n)]
    assert min(mi)>=0
    def outside(pt):
        y=val(pt,T)
        return min(vp(y[j]-sum(y[k]*A[i][j] for i,k in enumerate(piv)),p)
                   for j in range(m) if j not in piv)
    def line_zero():
        # Each saturated kernel column reduces to a multiple of Y.
        return (
          all(j in piv for j,(i,t) in enumerate(mons(T)) if t==0)
          and all(vp(A[l][j],p)>=1 for l,k in enumerate(piv) if mons(T)[k][1]==0
                  for j in range(m) if j not in piv))
    return E,mi,outside,line_zero
def run(T,p,c,e):
    # A long almost-collinear row and a shorter second layer.
    n=3*T+c
    X=[(i,p**(e+(i%3==0))*R.randrange(1,p)) for i in range(1,n+1)]
    P=X+[(n+j,j) for j in range(1,3)]
    assert len(P)<=len(mons(T)) and p>n+8
    E,_,_,_=elimin(P,T,p)
    _,m,_,_=elimin(P,3*T-1,p)
    _,_,off,_=elimin(P,3*T,p)
    assert sum(m)<=2*E and max(m)>0
    assert max(m[-2:])==0
    C["tables"]+=1;C["point"]+=sum(a>0 for a in m)
    extra={(n+x,y):off((n+x,y)) for x in range(3,7) for y in (0,1,p,p**2)}
    assert all(a<=max(m) for a in extra.values())
    C["off"]+=sum(a>0 for a in extra.values())
    for t in range(1,max(m)+1):
        S=[z for z,a in zip(P,m) if a>=t]
        _,_,_,line=elimin(S,T,p)
        assert line() and 1<=2*len(S)/(T+1)
        assert all(y%p==0 for (x,y),a in extra.items() if a>=t)
        C["levels"]+=1
for t in (5,6):
    for c in (1,2):
        for e in (1,2,4):run(t,37,c,e)
for p in fk.primes_upto(2000):
    if p<=5 or p%4!=3:continue
    d=lcm(*fk.periods(p))
    if any(q>5 for q in fac(d)):continue
    for v in range(-9,10):
        for w in range(-9,10):
            if gcd(v,w)!=1:continue
            z=pow(9,v,p)*pow(25,w,p)%p
            f=next(i for i in range(1,d+1) if pow(z,i,p)==1)
            assert sum(pow(z,i,p)==1 for i in range(d))==d//f
            L=max(abs(v),abs(w))
            if L*f<=30:
                u=abs(9**max(0,f*v)*25**max(0,f*w)-9**max(0,-f*v)*25**max(0,-f*w))
                assert u%p==0 and 0<u<225**30
                C["short"]+=1
print(dict(C))
