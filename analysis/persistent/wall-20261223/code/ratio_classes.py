#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/ratio_classes.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, root
from shared import divs

stats = Counter()
best = (F(1),)


def profile(p,h,g,d,sign):
    """All grid cells and actual outputs, allowing an independent z per cell."""
    global best
    x,y = root(p,h), root(p,g)
    a,b = gcd(h,d),gcd(g,d)
    D = lcm(h,g)
    assert D%d==0 and a*b==d*gcd(a,b)
    L = (h//a)*(g//b)
    assert L >= D//d and lcm(h//a,g//b)==D//d
    powers_h = [pow(x,i,p) for i in range(h)]
    powers_g = [sign*pow(y,j,p)%p for j in range(g)]
    values = {}
    winners, grid = {}, {}
    for i in range(a):
        for j in range(b):
            U, V = powers_h[i::a],powers_g[j::b]
            counts = Counter((u+v)%p for u in U for v in V)
            n0 = counts.pop(0,0)
            assert n0 in (0,L*d//D)
            key = pow(U[0]*pow(V[0],-1,p),D//d,p)
            grid[i,j] = key
            n,z = max(((n,z) for z,n in counts.items()),default=(0,1))
            assert n==values.setdefault(key,n)
            ux,vy = U[0]*pow(z,-1,p)%p,V[0]*pow(z,-1,p)%p
            # Output normalized to 1, ordered cosets represented by powers.
            assert pow(ux*pow(vy,-1,p),D//d,p)==key
            winners[key] = (pow(ux,h//a,p),pow(vy,g//b,p))
            assert n==sum(1 for u in U for v in V if (u+v)*pow(z,-1,p)%p==1)
            stats["cells"]+=1
            stats["points"]+=L
    assert len(values)==len(set(winners.values()))==d
    ordered = sorted(values.values(),reverse=True)
    assert Counter(grid.values())==Counter({q:a*b//d for q in values})
    S = 0
    for k,N in enumerate(ordered,1):
        S += N
        # P225 on the selected k distinct ordered pairs with common target 1.
        assert (S-k)*p<=4*L*k or (S-k)**3 <= 64*L*k*k
        stats["prefixes"] += 1
    if S and F(max(ordered)*d,S)>best[0]:
        best = (F(max(ordered)*d,S),p,h,g,d,sign,dict(Counter(ordered)))
    stats["projections"] += 1
    return grid,values,L


def unweighted():
    for p in fk.inert_primes(7,151):
        for h,g in product(divs((p-1)//2),repeat=2):
            for d,sign in product(divs(lcm(h,g)),(1,-1)):
                profile(p,h,g,d,sign)
    print("native prime labels with all divisor pairs",dict(stats),"largest ratio",best)


def lifts(x,c,n):
    """Multiply at the common part c and fix the other primary factors."""
    assert n%c==0 and gcd(n//c,c)==1
    return next(i for i in range(1,n+1) if (i-x)%c==0 and (i-1)%(n//c)==0)


def weighted(p,h,g,d):
    assert fk.is_inert(p) and lcm(h,g)==(p-1)//2
    a,b = gcd(h,d),gcd(g,d)
    c = gcd(a,b)
    assert gcd(c,d//c)==1
    units = [i for i in range(1,c+1) if gcd(c,i)==1]
    # Also test a conditional choice at every local prime, omitting equal slopes.
    forbidden = (1,)
    profiles = [profile(p,h,g,d,sign) for sign in (1,-1)]
    stats2 = Counter()
    for screen in (False,True):
        allow = [(lifts(i,c,a),lifts(j,c,b)) for i,j in product(units,repeat=2)
                 if not screen or all(gcd(i-t*j,c)==1 for t in forbidden)]
        assert allow
        for A,B in product(range(a),range(b)):
            r = gcd(A,B,c)
            for grid,values,L in profiles:
                counts = Counter(grid[i*A%a,j*B%b] for i,j in allow)
                m = max(counts.values())
                assert m*c <= 4**len(fk.factorize(c))*r*len(allow)
                w = sum(num*values[key] for key,num in counts.items())
                assert (F(w,len(allow))-1-F(4*L,p))**3 <= 64*L*F(m,len(allow))
                stats2["weighted"]+=1
                stats2["pairs"]+=len(allow)
                stats2["singular"]+=int(r>1)
                stats2["full"]+=int(r==c)
    print("weighted p,h,g,d,c",p,h,g,d,c,dict(stats2))


if __name__ == "__main__":
    unweighted()
    weighted(631,45,63,9)
    weighted(631,45,63,45)
    weighted(2311,165,231,105)
    weighted(331,165,165,15)
    print("all",dict(stats),"largest ratio",best,"PASS")
