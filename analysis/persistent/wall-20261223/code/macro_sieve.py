#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/macro_sieve.py"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from switch import fk, phi, divs, mu


def selberg(primes,z):
    D = [d for d in divs(primes) if d<=z]
    G = sum(F(1,phi(d)) for d in D)
    lam = {d: d/G*sum(F(mu(t//d)*mu(t),phi(t)) for t in D if t%d==0)
           for d in D}
    c = Counter()
    for d in D:
        for e in D:
            c[lcm(d,e)]+=lam[d]*lam[e]
    assert lam[1]==1 and max(map(abs,lam.values()))==1
    assert sum(x/k for k,x in c.items())==1/G
    return G,lam,c


def main():
    P = (3,5,7,11,13,17,19)
    Q = (31,37,41)
    Y0,Y1 = 105,1500
    Rs = range(Y0+2,Y1+1,2)
    G,lam,c=selberg(P,19)
    choices=divs(P)
    T=prod(P)
    pol={r:sum(val for k,val in c.items() if r%k==0) for r in choices}
    for r in choices:
        assert pol[r]==sum(val for i,val in lam.items() if r%i==0)**2
    @lru_cache(None)
    def D(r):
        a=sum(val/phi(k) for k,val in c.items() if gcd(k,r)==1)
        def law(d):
            return prod((F(1,t-1) if r%t else 0) if d%t==0 else
                        (1-F(1,t-1) if r%t else 1) for t in P)
        assert a==sum(pol[d]*law(d) for d in choices) and a>=0
        for d in choices:
            ref=F(phi(T//d),T)
            u=prod(F(t,t-1) for t in P if d%t==0 or r%t==0)
            assert law(d)<=ref*u
        return a
    assert sum(pol[d]*phi(T//d) for d in choices)==T/G
    for r in choices:
        D(r)
    ms=(11,13,17,19,23,29,31,37)
    def w(r):
        # Every subset contributes. This weight is bounded and nonnegative.
        return int(any(r%t==0 for t in ms))*(1+(r%11!=0 and r%17!=0))
    R0=divs(ms)
    weights={d:sum(mu(d//j)*w(j) for j in divs(fk.factorize(d))) for d in R0}
    principal = marked = count = 0
    for r in Rs:
        assert sum(v for d,v in weights.items() if r%d==0)==w(r)
        principal += D(gcd(T,r))*w(r)
        for q in Q:
            p=1+2*q*r
            assert sum(val for i,val in c.items() if p%i==0)>=int(fk.is_prime(p))
            count += 1
    groups=Counter()
    for d,w0 in weights.items():
        if d>Y1:
            continue
        h=F(Y1-Y0,2*d)
        actual=0
        for k,v in c.items():
            n=sum((r%d==0 and gcd(r,k)==1) for r in Rs)
            if gcd(d,k)>1:
                assert n==0
                groups["nonunits"]+=1
            else:
                assert abs(n-h*F(phi(k),k))<=2**len(fk.factorize(k))
                groups["crt"]+=1
            actual+=n*v/phi(k)
        assert actual==sum(D(gcd(r,T)) for r in Rs if r%d==0)
        marked+=actual*w0
    assert principal==marked
    print("switch",count,"points",len(choices)**2,"likelihood",dict(groups))
    print("principal",principal,"G",G)


def windows():
    # A coarser interval on q for a small, non-asymptotic comparison.
    for k in (12,16,20,22):
        X=2**k
        allw=square=good=prime=goodp=0
        for q in fk.primes_upto(1<<(k//2+1)):
            if not X**40<q**100<=X**46:
                continue
            for r in range(1, X//q+1, 2):
                p=1+2*q*r
                if p<=X:
                    continue
                assert p<=2*X and p%4==3
                allw+=1
                U=fk.factorize(r)
                mark=[l for l in U if l>3]
                keep=all(l>7 for l in mark) and max(U,default=1)**100<=X**46
                z=1-int(5 in U)-int(7 in U)
                assert z*z>=int(keep)
                square+=z*z
                good+=keep
                if fk.is_prime(p):
                    prime+=1
                    goodp+=keep
                    assert q in fk.factorize((p-1)//2)
        print("window",k,allw,square,good,prime,goodp)


if __name__=="__main__":
    main()
    windows()
