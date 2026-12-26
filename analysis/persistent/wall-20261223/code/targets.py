#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/targets.py"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def powers(a, n, p):
    z = 1
    for _ in range(n):
        yield z
        z = z * a % p


def all_counts(p, check):
    h, g = fk.periods(p)
    t = gcd(h, g)
    # Multiplication by the common subgroup on both summands is free.
    # One representative for each orbit of pairs has 0 <= a < h/t.
    torbit = list(powers(pow(9, h // t, p), t, p))
    which = [0] * p
    for i in range(1, p):
        if not which[i]:
            for r in torbit:
                which[r * i % p] = i
    row = list(powers(9, h // t, p))
    col = list(powers(25, g, p))
    for c in fk.CLASSES:
        xx = [v * 3**c[0] % p for v in row]
        yy = [v * 5**c[1] % p for v in col]
        cnt = [0] * p
        for a in xx:
            for b in yy:
                cnt[which[(a + b) % p]] += 1
        assert sum(cnt) == lcm(h, g)
        cnt[0] *= t
        mx = max(cnt[1:])
        z = cnt.index(mx, 1)
        sign = (pow(3, c[0] * h, p) + pow(5, c[1] * g, p)) % p == 0
        assert cnt[0] == sign * t
        if check:
            assert fk.fibre_counts(p, c) == [cnt[i] for i in which]
        assert len(fk.fibre(p, c, z)) == mx
        assert mx <= min(h, g) and cnt[0] <= min(h, g)
        a0 = max(0, p * mx - h * g)
        assert a0 * a0 <= p**3
        if h * g >= 300**3:
            assert (20 * max(0, p * mx - 4 * h * g))**3 <= (41 * p)**3 * h * g
        yield c, cnt[0], mx, z


def check_pairs(ps, data, cutoff):
    # Every ordered (p,p') price in (9), dropping only normalization/inflation.
    groups = defaultdict(list)
    for p in ps:
        h, g = fk.periods(p)
        q = fk.top_prime(p)
        s = q**fk.factorize(h).get(q, 0)
        t = q**fk.factorize(g).get(q, 0)
        groups[q].append((p, h, g, h // s, g // t, max(s, t)))
    assert len(groups) <= cutoff
    ordered = 0
    for c in fk.CLASSES:
        mass, total = F(0), F(0)
        for group in groups.values():
            row = F(0)
            for p, h, g, i, j, L in group:
                u = data[p, c]
                row += u
                for r, a, b, k, l, _ in group:
                    v = data[r, c]
                    d, e = gcd(i, k), gcd(j, l)
                    price = u / L if r == p else min(d * e * u * v,
                            u / max(a // d, b // e), v / max(h // d, g // e))
                    assert price >= u * v
                    ordered += 1
            total += row**2
            mass += row
        assert mass**2 <= cutoff * total
    return ordered


def iroot(n, k):
    a, b = 0, 1 << ((n.bit_length() + k - 1) // k)
    while a + 1 < b:
        m = (a + b) // 2
        if m**k > n:
            b = m
        else:
            a = m
    assert a**k <= n < (a + 1)**k
    return a


def panel(x, limit=None):
    y = iroot(x**453, 1000)
    ps = [p for p in fk.inert_primes(x + 1, 2 * x)
          if all(l**e <= y for l, e in fk.factorize(p - 1).items())]
    rows = ps[:limit]
    stats = defaultdict(int)
    data = {}
    for p in rows:
        h, g = fk.periods(p)
        stats["unequal"] += h != g
        stats["S3"] += p % 3 == 1
        assert fk.top_prime_power(p) <= y
        bound = iroot(p**1547, 2000)  # used only for reporting integer H,D
        stats["Hsmall"] += max(h, g) <= bound
        stats["Dsmall"] += lcm(h, g) <= bound
        for c, zero, nz, z in all_counts(p, p <= 1300):
            if p % 3 == 1 and c == (1, 0):
                assert zero == gcd(h, g)
            stats["zero"] += zero > 0
            stats["strict"] += zero > nz
            stats["triangle"] += h * g >= 300**3
            stats["nonzero"] += nz**2000 * p**1547 > (h * g)**2000
            stats["max"] += max(nz, zero)**2000 * p**1547 > (h * g)**2000
            data[p, c] = F(max(nz, zero), h * g)
    ordered = check_pairs(rows, data, y)
    print(x, y, len(ps), len(rows), *(stats[s] for s in
        "unequal S3 Hsmall Dsmall zero strict triangle nonzero max".split()), ordered,
        flush=True)


if __name__ == "__main__":
    alpha = 1 - F(453, 2000)
    assert 3 * alpha / 4 == F(580125, 10**6)
    assert (alpha + F(1, 2)) / 2 == F(63675, 10**5)
    checked = [p for p in fk.inert_primes(7, 1300)]
    for p in checked:
        list(all_counts(p, True))
    print("fibrekit full tables", 4 * len(checked))
    print("X y #S #used unequal S3 Hsmall Dsmall zero strict triangle nonzero max ordered")
    for x in (1000, 10000, 100000):
        panel(x)
    panel(1000000, 16)
    print("PASS")
