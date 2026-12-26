#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/common.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk, root, points


def series(x):
    # Natural logarithm on [1,2], with an explicit one-sided tail.
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    lo = 2*sum(t**j/j for j in range(1,24,2))
    return lo,lo+2*t**25/25/(1-t*t)


L2 = series(F(2))


@lru_cache(None)
def natlog(x):
    # For all calls below x >= 1.
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    assert k >= 0
    a,b = series(x/2**k)
    return a+k*L2[0],b+k*L2[1]


def entropy_low(counts, den):
    assert sum(counts)==den
    return sum(F(x,den)*natlog(F(den,x))[0] for x in counts if x)


def demands(n, den):
    assert 0 <= n < den
    return natlog(F(den,den-n))[1]


def bound(primes, projections, law, den, costs):
    worst = None
    for k in range(1,len(primes)+1):
        for A in combinations(range(len(primes)),k):
            hx = prod(t for t in (3,5) if any(projections[i][0]%t == 0 for i in A))
            gy = prod(t for t in (3,5) if any(projections[i][1]%t == 0 for i in A))
            counts = Counter()
            for (x,y),v in law.items():
                counts[(x%hx,y%gy)] += v
            lhs = sum(costs[i] for i in A)
            rhs = entropy_low(list(counts.values()),den)
            if worst is None or rhs-lhs < worst:
                worst = rhs-lhs
    return worst


def native(c):
    ps = (7,11,31)
    shapes = [fk.periods(p) for p in ps]
    grid = [(x,y) for x in range(15) for y in range(15)]
    bad = [{z: set(fk.fibre(p,c,z)) for z in range(p)} for p in ps]
    fs = []
    for x,y in grid:
        row = []
        for p,(h,g),mp in zip(ps,shapes,bad):
            z = (pow(3,2*x+c[0],p)+pow(5,2*y+c[1],p))%p
            assert (x%h,y%g) in mp[z]
            row.append(z)
        fs.append(row)
    choices = []
    for z in product(*(range(p) for p in ps)):
        i = next(i for i,row in enumerate(fs) if all(a!=b for a,b in zip(row,z)))
        choices.append((*z,i))
    count = [Counter() for _ in ps]
    law = Counter()
    Q,steps = 10**6,512
    regret = [0]*3
    for t in range(steps):
        # Integer proposal with base 2 and rounded exponents. The finite
        # test checks (U2) directly and does not invoke an asymptotic regret rate.
        lam = []
        for p,a in zip(ps,count):
            v = [2**(a[y]//Q**3) for y in range(p)]
            weights = [1+(Q-p)*w//sum(v) for w in v]
            weights[v.index(max(v))] += Q-sum(weights)
            assert min(weights)>0 and sum(weights)==Q
            lam.append(weights)
        now = Counter()
        for a,b,d,i in choices:
            now[i] += lam[0][a]*lam[1][b]*lam[2][d]
        assert sum(now.values()) == Q**3
        for i,w in now.items():
            law[grid[i]] += w
            for j,y in enumerate(fs[i]):
                count[j][y] += w
                regret[j] += lam[j][y]*w
        if t == 0:
            init = bound(ps,shapes,law,Q**3,[demands(r,Q**4) for r in regret])
            assert init > 0
    den = Q**3*steps
    costs = [demands(max(a.values()),den) for a in count]
    margin = bound(ps,shapes,law,den,costs)
    assert margin > 0
    assert margin > F(287,1000) and init > F(39,100)
    print("c",c,"choices",len(choices),"states",len(law),
          "initial U3",float(init),"U2",float(margin))


def toy():
    used = set()
    classes = []
    worst_good = 1
    for d,N in ((3,6),(5,16),(15,1)):
        found = 0
        for p in range(2*d+1,100000,4*d):
            if p in used or not fk.is_inert(p):
                continue
            x = root(p,d)
            if len({pow(pow(x,j,p)-1,d,p) for j in range(1,d)}) != d-1:
                continue
            h,g,zero = points(p,(0,1),0,(x,p-x))
            assert h == g == d and set(zero) == {(a,(a+(d-1)//2)%d) for a in range(d)}
            used.add(p)
            found += 1
            classes.append(d)
            if found == N:
                break
        assert found == N
        if d<15:
            worst_good *= min(d*d-N,d*d-d-(N-1))
    # A zero cross-target does nothing if an earlier diagonal was removed.
    # Otherwise keep the first survivors times the off-diagonal second survivors.
    assert (9-6)*(25-16-5) >= worst_good == 5
    # A separate measure for (U2) deletes both diagonals unconditionally.
    law = {(x,y):1 for x in range(15) for y in range(15)
            if all((2*y+1-2*x)%d for d in (3,5))}
    assert len(law)==120
    assert (6*natlog(F(3,2))[0] > natlog(F(9))[1] and
            16*natlog(F(5,4))[0] > natlog(F(25))[1])
    values = {}
    for d in (3,5,15):
        n = max(Counter((x%d,y%d) for x,y in law).values())
        values[d] = demands(n,len(law))
        assert F(n,len(law)) == F(1,{3:6,5:20,15:120}[d])
    margin = None
    for i,j,k in product(range(7),range(17),range(2)):
        if not i+j+k:
            continue
        support = (6 if i+k else 1)*(20 if j+k else 1)
        v = natlog(F(support))[0]-(i*values[3]+j*values[5]+k*values[15])
        assert v>0
        margin = v if margin is None else min(v,margin)
    assert margin > F(697,1000)
    print("toy",len(used),"max prime",max(used),"avoiders >=",worst_good-1,
          "distinct profiles",7*17*2-1,"margin",float(margin))


if __name__ == "__main__":
    for c0 in fk.CLASSES:
        native(c0)
    toy()
