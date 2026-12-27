#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/light.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, points, root


def bounds():
    j, b, c = 7, F(3894, 10000), F(1, 10000)
    # At v=log V >= 10^7, exp(-v/2) <= 48/v^3.
    v = 10**7
    assert F(3*(v+4)*48, v**3)+F(14,v) < F(1, 10**5)
    E = F(j, 3)+j*c+(j+1)*F(1,10**5)-(j-1)*b
    assert E == -F(343, 150000) < -F(1, 500)
    assert 1-b*F(j-1, j) < F(2, 3)
    assert F(1, 2*3500+1) > F(1,10**4)
    assert F(10*10**4, 2**100) < F(1, 10**5)
    price = F(955,990)+F(2*500**6, 10**35)
    assert price < F(965,1000)
    print("H2 exponent", E, "H6 upper", price, "PASS")
    n = 0
    for delta in [F(1,5), F(1,4)]:
        for x in range(101):
            for y in range(101):
                B, t = F(x,100), F(y,100)
                lhs = max(0, min(1, B+t)-delta)/(1-delta)
                rhs = B*B/(4*delta*(1-delta)*F(99,100))+2*500**6*t**7
                assert lhs <= rhs
                n += 1
    print("H6 grid", n)


@lru_cache(None)
def factors(x):
    return tuple(fk.factorize(x))


def lowlaw(H, G):
    """Uniform on a sequentially allowed set. Its shift depends on earlier blocks."""
    primes = sorted(factors(lcm(H,G)))
    data = []
    z = 1
    oldH = oldG = 1
    for t in primes:
        a, b = gcd(t,H), gcd(t,G)
        keep = a*b-(a*b)//(4 if t <= 31 else 5)
        data.append((a,b,keep,oldH,oldG))
        z *= keep
        oldH *= a
        oldG *= b
    assert (oldH,oldG) == (H,G)  # The test panels have squarefree low periods.
    states = set()
    for x in range(H):
        for y in range(G):
            if all(((x%a)*b+(y%b)-(x%u)-2*(y%v))%(a*b) < k for a,b,k,u,v in data):
                states.add((x,y))
    assert len(states) == z
    return states


def bound_tuple(row, seq, den):
    # Three upper bounds on E product tau, with the common divisor den**7
    # factored out. In this test s=n/q = lcm(h,g)/q.
    h0 = g0 = L = 1
    num0 = num1 = num2 = 1
    for i in seq:
        h, g, s, w = row[i]
        d, e = gcd(h,h0), gcd(g,g0)
        assert lcm(h,g) == s and gcd(h,g) == 5
        assert d*e <= 5*gcd(s,L)
        m = w*den
        assert m.denominator == 1
        num0 *= d*e*m.numerator
        num1 *= 5*gcd(s,L)*m.numerator
        num2 *= 5*gcd(s,L)
        h0, g0, L = lcm(h0,h), lcm(g0,g), lcm(s,L)
    inflation = prod(F(4,3) if t <= 31 else F(5,4) for t in factors(L))
    assert num0 <= num1
    return num0*inflation, num1*inflation, num2


def panel(q, rs):
    labels = []
    for r in rs:
        h, g = 5*r, 15*q
        p = 1+2*15*r*q
        assert fk.is_inert(p) and gcd(h,g) == 5 and lcm(h,g) == (p-1)//2
        assert max(factors(h*g)) == q
        labels.append((p,h,g,root(p,h),p-root(p,g)))
    H = lcm(*(h for p,h,g,x,y in labels))
    G = 15
    den = lcm(*(h*g for p,h,g,x,y in labels))
    allowed = lowlaw(H,G)
    Y = max((p-1)//(2*q) for p, *_ in labels)
    X = max(p for p, *_ in labels)
    seen = active = 0
    for c, mode in product(fk.CLASSES, range(2)):
        row = []
        grid = {}
        for i,(p,h,g,x,y) in enumerate(labels):
            target = (x**c[0]+y**c[1])%p if mode else 0
            hh, gg, pts = points(p, c, target, (x,y))
            assert (hh,gg) == (h,g)
            w = F(len(pts),h*g)
            if target == 0:
                assert w in (0,F(1,lcm(h,g)))
            row.append((h,G,(p-1)//(2*q),w))
            for a,b in pts:
                for j in range(a,H,h):
                    key = (j, b%G)
                    if key in allowed:
                        grid.setdefault(key,[0]*len(labels))[i] += 1
        hist = Counter(tuple(t) for t in grid.values())
        assert all(max(t) <= 1 for t in hist)
        total = F(sum(m*sum(t)**7 for t,m in hist.items()), len(allowed)*q**7)
        direct = sum0 = sum1 = sum2 = 0
        for seq in product(range(len(labels)),repeat=7):
            actual = F(sum(m*prod(t[i] for i in seq) for t,m in hist.items()),
                       len(allowed)*q**7)
            b0, b1, b2 = bound_tuple(row,seq,den)
            assert actual*den**7 <= b0 <= b1
            direct += actual
            sum0 += b0
            sum1 += b1
            sum2 += b2
            seen += 1
            active += actual > 0
        assert total == direct and total*den**7 <= sum0 <= sum1
        assert sum1 <= (max(x[3] for x in row)*den)**7*sum2*2**len(factors(lcm(H,G)))
        # Complete H5 check, including the effect of repeated tuples.
        Ls = {1}
        for i in range(7):
            Ls |= {lcm(L,r[2]) for L in Ls for r in row}
        B = max(2**len(factors(L)) for L in Ls)
        for L in Ls:
            assert sum(gcd(s,L) for s in range(1,Y+1)) <= Y*B
        assert sum2 <= (5*Y*B)**7 and Y <= X//q
    print("q", q, "pairs", H*G, "allowed", len(allowed), "ordered", seen,
          "active", active)


if __name__ == "__main__":
    bounds()
    for q, rs in [(17,(7,91,143)), (19,(11,13,77)), (37,(11,13,143)), (53,(7,11,143))]:
        panel(q,rs)
