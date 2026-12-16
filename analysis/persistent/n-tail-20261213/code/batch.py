#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/batch.py"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement as multi,product
from math import gcd,lcm,prod,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,divisors,delta,inflation,fee,multiplier,fk


def loss(n):
    return F((n-1)**(n-1),n**n)


def matrices(labels):
    @cache
    def rect(t):
        return tuple(lcm(*(getattr(labels[i][0],k) for i in t)) for k in ('m','n'))
    @cache
    def raw(t):
        if not t:return F(1)
        caps=[]
        for i in set(t):
            j=t.index(i)
            u=t[:j]+t[j+1:]
            m,n=rect(u)
            x,w=labels[i]
            a,b=gcd(m,x.m),gcd(n,x.n)
            caps.append(raw(u)*min(a*b*w,F(1,max(x.h//a,x.g//b))))
        return min(caps)
    return raw


def histories(r):
    # An arbitrary adaptive law, taking the maximal allowed density,
    # including a last partially occupied point at each prime.
    P={}
    for i,j in product(range(r),repeat=2):
        z=0;d=F(1)
        for l,e in sorted(fac(r).items()):
            m=l**e
            k=(z+i%m*m+j%m)%(m*m)
            z=z*47+k
            d*=min(1,max(0,(1-delta(l))*m*m-k))/(1-delta(l))
        if d:P[i,j]=d
    assert sum(P.values())==r*r,(r,sum(P.values()))
    return P


def model(r):
    def component(l,k,e):
        if not k:return 1-F(inflation(l),l)
        return F(inflation(l),l**k)*(1 if k==e else F(l-1,l))
    P={d:prod(component(l,fac(d).get(l,0),e) for l,e in fac(r).items()) for d in divisors(r)}
    assert sum(P.values())==1
    for t in divisors(r):
        assert sum(p for d,p in P.items() if d%t==0)==F(inflation(t),t)
    return P


def trial(primes,c,mode,stat):
    cells=[Cell(*fk.periods(p)) for p in primes]
    q=cells[0].ell
    assert all(x.ell==q for x in cells)
    r=lcm(*(x.r for x in cells))
    H=histories(r)
    T=Counter()
    counts=[];labels=[]
    for p,x in zip(primes,cells):
        z=0 if mode==0 else (pow(3,c[0],p)+pow(5,c[1],p))%p
        pts=fk.fibre(p,c,z)
        counts.append(Counter((i%x.m,j%x.n) for i,j in pts))
        labels.append((x,F(len(pts),x.h*x.g)))
    full=[(x,F(1,x.H)) for x in cells]
    exact=matrices(labels);base=matrices(full)
    for (i,j),d in H.items():
        T[tuple(S[i%x.m,j%x.n] for S,x in zip(counts,cells))]+=d
    model_law=model(r)
    facs=[x.h//x.m*(x.g//x.n) for x in cells]
    for n in range(1,5):
        tot=F(0)
        for t in multi(range(len(primes)),n):
            stat[n]+=1
            v=lcm(*(cells[i].r for i in t))
            I=inflation(v)
            actual=sum(prod(u[k] for k in t)*d for u,d in T.items())/(r*r*prod(facs[k] for k in t))
            major=F(I,v)*prod(F(cells[i].r,cells[i].H) for i in t)
            eps=min(labels[i][1]*cells[i].H for i in t)
            assert actual<=I*exact(t)<=min(I*base(t),eps*major)<=major
            stat['strict']+=int(I*base(t)<major)
            if n==2:
                x,y=(cells[i] for i in t)
                assert I*base(t)*multiplier(q)==fee(x,y)
            if mode==0:
                assert actual<=F(I,v)*prod((F(1,cells[i].L) if labels[i][1] else 0) for i in t)
            tot+=major*factorial(n)/prod(factorial(z) for z in Counter(t).values())
        assert tot==sum(p*sum(F(x.r,x.H) for x in cells if d%x.r==0)**n for d,p in model_law.items())
        stat['law']+=1
    if mode==0:
        for h in [F(1,100),F(1,30),F(1,8),F(1,2)]:
            actual=sum(d*max(0,sum(F(k,f) for k,f in zip(u,facs))-h) for u,d in T.items())/(r*r)
            bound=sum(p*max(0,sum(F(1,x.L) for x,w in labels if w and d%x.r==0)-h) for d,p in model_law.items())
            assert actual<=bound
            stat['zero']+=1


def main():
    stat=Counter()
    for primes in ((7,19,163,487,1459),(11,31,151,251,751),(43,71,211,491,1471),
                   (23,67,331,727,3631),(23,67,331,463,727,2311),(79,131,547,911,2731),(223,2591)):
        for c in product((0,1),repeat=2):
            for mode in (0,1):
                trial(primes,c,mode,stat)
    for k in [9,25,27,45,81,175,231,441,2025,65535]:model(k)
    for n in range(1,18):
        for j in range(1,181):
            u=F(j,35)
            assert max(0,u-1)<=loss(n)*u**n
        if n>=2:
            u=F(n,n-1)
            assert u-1==loss(n)*u**n
    assert F(798137,10**6)+F(20186,10**5)<1
    assert F(44,218)<F(20186,10**5)
    print(stat)
if __name__=='__main__':main()
