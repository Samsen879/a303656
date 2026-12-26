#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/ray_energy.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,isqrt,lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from signed_height import phi
from radius import rays
from common import natlog


@lru_cache(None)
def shape(h,g):
    D=lcm(h,g)
    divs=fk.factorize(D)
    top=max(divs)
    L=top**divs[top]
    m,n=h//gcd(h,L),g//gcd(g,L)
    return h,g,D,top,L,m,n,max(h,g),D//L


def row(p,t):
    h,g,D,q,L,m,n,H,r=p
    x,y,E,k,J,v,w,G,s=t
    assert q==k
    i=gcd(m,v)
    j=gcd(n,w)
    return min(F(i*j,H*G),F(1,H*max(x//i,y//j)),F(1,G*max(h//i,g//j)))


def prices():
    groups=defaultdict(list)
    for h in range(1,300,2):
        for g in range(1,300,2):
            if 1<lcm(h,g)<=255:
                p=shape(h,g)
                groups[p[3]].append(p)
    counts=Counter()
    largest=F()
    for arr in groups.values():
        for p,t in product(arr,repeat=2):
            v=F(gcd(p[8],t[8]),p[2]*t[2])
            c=row(p,t)
            gamma=max(F(p[7],min(p[:2])),F(t[7],min(t[:2])))
            assert v<=gamma*c
            assert p[2]*gcd(*p[:2])==p[0]*p[1]
            counts['all']+=1
            if v>c:
                counts['loss']+=1
            if v==gamma*c and gamma>1 and min(*p[:2],*t[:2])>1:
                counts['sharp']+=1
                largest=max(largest,gamma)
    assert counts['sharp']>0
    print("period matrix",dict(counts),"largest equality ratio",largest)


@lru_cache(None)
def units(n):
    return tuple(x for x in range(n) if gcd(x,n)==1)


@lru_cache(None)
def histogram(p,c,i,j):
    h,g=fk.periods(p)
    D=lcm(h,g)
    hits=defaultdict(list)
    for w in units(D):
        a=((w*i-c[0])*pow(2,-1,h))%h
        b=((w*j-c[1])*pow(2,-1,g))%g
        z=(pow(3,2*a+c[0],p)+pow(5,2*b+c[1],p))%p
        assert (a,b) in known(p,c,z)
        hits[z].append(w)
    return hits


@lru_cache(None)
def known(p,c,z):
    return frozenset(fk.fibre(p,c,z))


def direct(ps,c,i,j):
    p,t=ps
    A,B=(shape(*fk.periods(k)) for k in ps)
    u=gcd(A[-1],B[-1])
    R=lcm(A[-1],B[-1])
    assert A[3]==B[3]
    a,b=(histogram(k,c,i,j) for k in ps)
    ca={z:Counter(w%A[-1] for w in W) for z,W in a.items()}
    cb={z:Counter(w%B[-1] for w in W) for z,W in b.items()}
    counts=Counter()
    for x in units(R):
        left=[(z,ct[x%A[-1]]) for z,ct in ca.items() if x%A[-1] in ct]
        right=[(z,ct[x%B[-1]]) for z,ct in cb.items() if x%B[-1] in ct]
        for z,v in left:
            for w,h in right:
                counts[z,w]+=v*h
    for (z,w),n in counts.items():
        compatible=sum(1 for x in a[z] for y in b[w] if (x-y)%u==0)
        assert n==compatible
        exact=F(n,phi(R)*phi(A[4])*phi(B[4]))
        assert exact==F(compatible*phi(u),phi(A[2])*phi(B[2]))
        assert exact<=F(len(a[z])*len(b[w])*phi(u),phi(A[2])*phi(B[2]))
    return len(counts)


def finite():
    groups=defaultdict(list)
    n=rows=pairs=0
    for p in fk.inert_primes(7,200):
        h,g=fk.periods(p)
        D=lcm(h,g)
        R=min(4,isqrt((D-1)//2))
        for c in fk.CLASSES:
            allhits=Counter()
            for i,j in rays(R):
                allhits.update({z:len(a) for z,a in histogram(p,c,i,j).items()})
            for z,k in allhits.items():
                assert k*gcd(h,g)<=D*len(known(p,c,z))
                rows+=1
        groups[shape(h,g)[3]].append(p)
    for arr in groups.values():
        for p,t in product(arr,repeat=2):
            pairs+=1
            for c in fk.CLASSES:
                for i,j in rays(1):
                    n+=direct((p,t),c,i,j)
    print("native histogram tests",rows,"ordered pairs",pairs,"pair cells",n)


def bounds():
    # P-WALL-66 exact panel. The 16 sets of units are precisely the omitted rays.
    q=257
    R=3
    W=rays(R)
    m=len(W)
    missing=Counter()
    for i,j in W:
        for x in units(q):
            missing[x*i%q,x*j%q]+=1
    assert m==16 and len(missing)==4096 and max(missing.values())==1
    exact=sum(F(sum(missing[x*i%q,x*j%q] for x in units(q)),phi(q))**2 for i,j in W)
    assert exact==m
    coarse=F(len(missing)**2,q*q)
    assert coarse>=m*F(phi(q),q)**2
    print("one-block example",m,exact,"row price",coarse)
    # Explicit bound for log 225 and the choice of delta for s blocks.
    assert natlog(F(225))[1]<6
    for s in range(1,1001):
        v=F(2*s,2*s-1)**(2*s-2)*F(s*s,2*s-1)
        assert v<3*s
    print("load checks PASS")


if __name__=="__main__":
    prices()
    finite()
    bounds()
