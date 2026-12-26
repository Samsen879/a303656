#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/stop_square.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from trees import fk, raw, PRIMES, SIZES, SUP

stats = Counter()
SCALE = 10**28


def square_root_interval(x):
    # Smallest grid bracket including sqrt(x).
    assert x >= 0
    lo = isqrt(x.numerator*SCALE**2//x.denominator)
    a = F(lo,SCALE)
    b = a if a*a == x else a + F(1,SCALE)
    assert a*a <= x <= b*b
    return a,b


@lru_cache(None)
def lambdas(b,s):
    if not s:
        return F(1),F(1)
    x,y = square_root_interval(b/s)
    lower,upper = (1-x)**(-s),(1-y)**(-s)
    if s >= 2 and b*s >= s-1:
        r,t = square_root_interval(1-s*(1-b))
        for x,y in (((1-t)/s,(1-r)/s),((1+r)/s,(1+t)/s)):
            if x > F(1,2):
                continue
            # The equal case on the boundary is already evaluated.
            assert y <= F(1,2)
            l,h = 1/(y*(1-x)**(s-1)),1/(x*(1-y)**(s-1))
            if l > upper:
                stats["strict mixed extrema"] += 1
            lower,upper = max(lower,l),max(upper,h)
    assert upper-lower < F(1,10**19)
    return lower,upper


def grid():
    for b in map(F,("1/16","1/4","1/2","2/3","3/4","8/9","15/16","99/100")):
        for s in range(1,8):
            lo,hi = lambdas(b,s)
            for vals in combinations_with_replacement(range(16),s):
                if sum(i*i for i in vals)*b.denominator > 256*b.numerator:
                    continue
                assert hi*prod(16-i for i in vals) >= 16**s
                stats["grid"] += 1
    for b in (F(1,4),F(3,4),F(7,8)):
        print("weights",b,[round(float(lambdas(b,s)[1]),9)
                            for s in (0,1,2,3,4,8,16,32,64)])
    assert stats["strict mixed extrema"]>0


def check_kernel(masks,order,b):
    # Full path law up to the stopping round. The first hitting round
    # is charged, but no transition out of a stopped state is used.
    live={(-1,-1,-1):(F(1),F(0))}
    frozen=F()
    old=0
    total=F()
    weighted=F()
    majorant=F()
    for i in order:
        group = [j for j,s in enumerate(SUP)
                 if (s >> i)&1 and (s & ~(old|(1<<i))) == 0]
        m = SIZES[i]
        pending={}
        values={}
        combos = [range(SIZES[j]) if (old>>j)&1 else [-1] for j in range(3)]
        for state in product(*combos):
            kids=[state[:i]+(d,)+state[i+1:] for d in range(m)]
            flags=[masks[tuple(max(0,w) for w in y)] for y in kids]
            banned=sum(1<<j for j in group)
            ok=[y for y,z in zip(kids,flags) if not z & banned]
            a=1-F(len(ok),m)
            ts={j:F(sum((z>>j)&1 for z in flags),m) for j in group}
            assert a<=sum(ts.values(),F())
            values[state]=ts
            if state not in live:
                continue
            prob,cost=live[state]
            stats["live"] += 1
            assert cost < b
            cost+=a*a
            total+=prob*a*a
            if cost>=b:
                stats["stops"]+=1
                frozen+=prob
                continue
            assert ok
            for y in ok:
                pending[y]=(prob/len(ok),cost)
        for support in range(8):
            if support & ~old:
                continue
            law=Counter()
            for state,(prob,cost) in live.items():
                law[tuple(state[j] for j in range(3) if (support>>j)&1)]+=prob
            size=prod(SIZES[j] for j in range(3) if (support>>j)&1)
            factor=lambdas(b,support.bit_count())[1]
            for value in law.values():
                assert value*size <= factor
                stats["marginals"]+=1
        for j,k in product(group,repeat=2):
            support=(SUP[j]|SUP[k]) & old
            factor=lambdas(b,support.bit_count())[1]
            charge=sum(v[j]*v[k] for v in values.values())/len(values)
            actual=sum((v[0]*values[u][j]*values[u][k]
                        for u,v in live.items()),F())
            assert actual<=factor*charge
            stats["ordered"]+=1
            weighted+=actual
            majorant+=factor*charge
        live=pending
        old |= 1<<i
        assert frozen+sum((v[0] for v in live.values()),F())==1
    assert all(masks[state]==0 for state in live)
    assert b*frozen<=total<=weighted<=majorant
    if majorant<b:
        assert live
        stats["passes"]+=1
    stats["trees"]+=1


def original():
    for c in fk.CLASSES:
        for mode in range(4):
            z=[]
            for p in PRIMES:
                counts=fk.fibre_counts(p,c)
                if mode==0:
                    z.append(counts.index(max(counts)))
                elif mode==1:
                    z.append((3**c[0]+5**c[1])%p)
                elif mode==2:
                    z.append(0)
                else:
                    z.append((p//2+1)%p)
            masks,_,_=raw(c,z)
            for order in ((0,1,2),(2,0,1),(1,2,0)):
                for b in (F(1,16),F(1,4),F(3,4),F(7,8)):
                    check_kernel(masks,order,b)
    assert stats["stops"] and stats["passes"]


def polynomial_gap():
    # Lower construction with independent first filters, ideal proportions.
    for u in (F(1,5),F(1,2),F(4,5),F(1)):
        b=u*u
        for m in (32,64,128,256):
            n=m*m
            target=u/m-F(1,n)
            # Keeping units disjoint is verified separately in the field test.
            ratio=(1-u/m)/(1-target)
            c=(b-n*target*target)*m*ratio**n/u
            assert c>F(13,20)
            if c<=F(7,10):
                print("below .7",u,m,float(c))
                stats["below .7"]+=1
            # Reformulated without the exponential size of a prime window.
            stats["scale"]+=1


if __name__=="__main__":
    grid()
    original()
    polynomial_gap()
    print(dict(stats),"PASS")
