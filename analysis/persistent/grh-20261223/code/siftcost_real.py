# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftcost_real.py
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import ceil, gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftdir_real import Item, Y, I, J, j, divs, powers, common, prime, fk

TRIAL = [(251, 3**2*17*5**5), (1009, 3*37*5**4), (2003, 3**3*41*43),
         (10007, 3*97*5*7), (50021, 3*127*5), (1000003, 3*41)]
B, H, Y0 = 55, 97, 13
T = 2**40


def make(q, u):
    assert powers(q) == ((q, 1),) and u%3 == 0
    lo, hi = (1 << 40)//(q*u), (3 << 39)//(q*u)
    tried = good = 0
    out = []
    for f in range((lo+1)|1, hi+1, 2):
        factors = dict(powers(u*f))
        if max(factors) > 251 or max(factors) >= q:
            continue
        tried += 1
        m = q*u*f
        p = 2*m+1
        ok = prime(p, {2: 1, q: 1, **factors})
        assert ok == fk.is_inert(p)
        if not ok:
            continue
        good += 1
        x = Item(p, q, {q: 1, **factors})
        if x.C != 1 or x.index > 4096:
            continue
        assert x.q == q and x.r == x.v0 and x.active(2)
        assert m < min(q**8, 1 << 140) and m%(q*q) and q < 1 << 21
        assert (x.Y-1)*m < Y*I(x.r) <= x.Y*m
        out.append(x)
    print('labels', q, u, tried, good, len(out))
    return out


def scaled(x):
    a = x*T
    assert a.denominator == 1
    return a.numerator


@cache
def cut(d):
    v = defaultdict(int)
    small = 0
    for e in divs(d):
        if e <= B:
            small += scaled(j(e))
        else:
            v[powers(e)[-1][0]] += scaled(j(e))
    assert sum(v.values())+small == scaled(J(d))
    z = 1
    for l, a in powers(d):
        end = z*l**a
        remove = sum((j(e) for e in divs(end) if e <= B and e%l == 0), F(0))
        assert v[l] == scaled(J(end)-J(z)-remove)
        z = end
    return small, sum(w for p, w in v.items() if p <= Y0), \
        [(p, w) for p, w in v.items() if p > Y0 and w]


def cost(x):
    return ceil(F(x)*10**36/(T*Y*Y))


def pairs(q, v):
    rows = defaultdict(lambda: [0, 0, 0, 0])
    low = direct = 0
    gap = hits = 0
    for x, y in combinations(v, 2):
        d = gcd(x.r, y.r)
        c = common(x, y, d, 256)
        s, a, high = cut(d)
        w, u = 2*x.Y*y.Y, 2*(x.Y-1)*(y.Y-1)
        low += w*a
        z = a
        for l, k in high:
            same = x.line(l) == y.line(l)
            assert same == (c%l == 0)
            if same:
                rows[l][0] += w*k
                rows[l][2] += u*k
                z += k
            rows[l][1] += u*k
            rows[l][3] += w*k
        psi = max(0, H*scaled(c/I(d))-(H-1)*s-scaled(J(d)))
        assert psi <= (H-1)*z
        direct += w*psi
        gap += bool(high)
        hits += bool(psi)
    base = sum((F(a, min(250, l-1)) for l, (z, a, _, _) in rows.items()), F(0))
    match = sum(z for z, a, _, _ in rows.values())
    pos = sum((max(F(0), z-F(3*a, min(250, l-1))) for l, (z, a, _, _) in rows.items()), F(0))
    positive = sum(1 for l, (_, _, a, b) in rows.items() if min(250, l-1)*a > 3*b)
    assert direct <= (H-1)*(low+match) and base > 0
    assert 5*match < 6*base
    print('pairs', q, len(v)*(len(v)-1)//2, gap, hits, len(rows),
          cost(F(direct, H)), cost(low), cost(match), cost(base), cost(pos),
          ceil(10**6*match/base), positive, flush=True)
    return match, base, pos


def main():
    total = base = pos = 0
    for q, a in TRIAL:
        x, y, z = pairs(q, make(q, a))
        total += x
        base += y
        pos += z
    print('sum', cost(total), cost(base), cost(pos), ceil(10**6*total/base))


if __name__ == "__main__":
    main()
