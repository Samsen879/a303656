#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/shared.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk
from targets import iroot


@lru_cache(None)
def divs(n):
    out = [1]
    for p, a in fk.factorize(n).items():
        out = [x*p**b for b in range(a+1) for x in out]
    return tuple(out)


def project(h, g, d, pts):
    a, b = gcd(d,h), gcd(d,g)
    return a*b, Counter((x%a,y%b) for x,y in pts)


def check(p, c, z, counts):
    h, g = fk.periods(p)
    K = h*g
    D = lcm(h,g)
    q = max(fk.factorize(D))
    r = D//q**fk.factorize(D)[q]
    n = (p-1)//2
    assert n % D == 0 and n//q % r == 0
    pts = fk.fibre(p,c,z)
    W = min(D, iroot(K*K,3),p)
    assert len(pts)*W <= 5*K
    eta = F(q, 2**24*n)
    bad = set()
    total = F(0)
    for d in divs(r):
        G, cells = project(h,g,d,pts)
        N = K//G
        assert G == d*gcd(d,gcd(h,g)) and d*N >= D
        m2 = F(G*sum(x*x for x in cells.values()),K*K)
        # An all-d bound using min(D, K^(2/3), p).
        assert m2*W**2 <= 95*d
        if not z:
            assert m2 in (0,F(d,D*D))
            counts["zero"] += bool(pts)
        else:
            limit = 2+F(8*N,p)+eta*d*N
            marked = {key for key, val in cells.items() if val > limit}
            drop = {(x,y) for x,y in pts if (x%gcd(h,d),y%gcd(g,d)) in marked}
            price = F(512*G,d*d*K*K*eta**2)
            assert F(len(drop),K) <= price <= 512/(K*eta)**2
            counts["paid"] += bool(drop)
            total += price
            bad |= drop
        counts["cells"] += 1
    assert F(len(bad),K) <= total
    counts["removed"] += len(bad)
    keep = set(pts)-bad
    for d in divs(r):
        G, cells = project(h,g,d,keep)
        u = max(cells.values(),default=0)
        if z:
            assert F(u*G,K) <= F(2*d,D)+F(8,p)+eta*d
            original = max(project(h,g,d,pts)[1].values(),default=0)
            diff = F(original*G,K)-F(4,p)
            if diff > 0:
                q0 = q if gcd(h,g)%q == 0 else 1
                assert diff**3*K*D*q0 <= 125*d**3
        else:
            assert F(u*G,K) <= F(d,D)
    counts["targets"] += 1


def gcd_sums():
    counts = Counter()
    for k in range(4,15):
        X = 2**k
        groups = defaultdict(list)
        for p in fk.inert_primes(X+1,2*X):
            D = lcm(*fk.periods(p))
            q = max(fk.factorize(D))
            groups[q].append(((p-1)//(2*q),D//q**fk.factorize(D)[q]))
        for q, group in groups.items():
            y = X//q
            assert len(set(m for m,r in group)) == len(group)
            assert all(m%r == 0 and m <= y for m,r in group)
            ds = Counter(d for m,r in group for d in divs(m))
            total = sum(gcd(a,b) for (a,_),(b,_) in product(group,repeat=2))
            upper = sum(d*w*w for d,w in ds.items())
            assert total <= upper and all(w <= y//d for d,w in ds.items())
            counts["pairs"] += len(group)**2
            # Every prefix lcm of length <= 2, not necessarily distinct.
            if k > 11:
                continue
            Ls = {1}
            for _ in range(2):
                Ls |= {lcm(L,r) for L in Ls for m,r in group}
            for L in Ls:
                assert sum(gcd(r,L) for m,r in group) <= sum(gcd(m,L) for m,r in group)
                assert sum(gcd(m,L) for m,r in group) <= y*len(divs(L))
            counts["prefixes"] += len(Ls)
    print(dict(counts))


def constants():
    assert F(4,3)**3 < F(8,3)
    assert 2*95*16*2*2 < 20000
    assert 512*16 == 8192
    for a in (1000, 100000, 10**10):
        eps = F(1,a)
        J = 12*a
        assert 1-J*eps/4 == -2
        assert -2*eps+2*eps/3 == -4*eps/3
        for i in range(1,501):
            Q = F(i,1000)
            s = F(1,2)+Q-eps
            assert 2-2*s+2*Q-2*eps/3 == 1+4*eps/3
            for common in (0,1):
                s = (3+common)*Q-eps
                assert (3-s+common*Q)/3 == 1-Q+eps/3
    print("constants and exponents PASS")


if __name__ == "__main__":
    C = Counter()
    for p in fk.inert_primes(7,151):
        for c,z in product(fk.CLASSES,range(p)):
            check(p,c,z,C)
    for p,z in [(1483,679),(2003,2),(2347,347),(2731,2),(3571,2),(4447,2836),
                (4591,246),(4931,3937),(4951,4192),(5347,2921),(6763,1759)]:
        for c in fk.CLASSES:
            check(p,c,z,C)
    print(dict(C))
    assert C["paid"] and C["zero"]
    gcd_sums()
    constants()
