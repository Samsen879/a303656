#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/model_bounds.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd


def outer():
    # Exponents only. No factor of size 2**r is constructed.
    b = 128
    r, L, K = 1 << b, 1 << 32, 1 << 64
    q = r*r
    assert 16*K*b*400 <= r
    assert (128*r+2)*400 <= r*r
    assert 100*(2*r*r//100 + 16*b + 20) <= r**16
    assert 16*b+1 <= r//4
    assert 2*b >= 104+8
    assert (L-2)*b >= 21+5
    assert F(4*(L+1), K) <= F(1, 2**29)
    assert (F(2) + F(1, 2**29))**8 <= 2**9
    assert (F(2, K)+F(1, q))*(F(1, 2)+F(1, 2*q)) <= F(2, K)
    c = F(q+1, q-1)
    assert F(4, K)**2+c*(1-F((q-1)**2, 4*q*q)) < F(19, 25)
    assert F(19, 25)**3 <= F(1, 2)
    assert 1024*b < r and 2*1024*b < r
    assert 16*K*r*b < r*r
    assert 2*(r+2*b*(8*K*1024*b+64)) + 4 < 2*K*r
    assert 2*(r*b+2*b*24*r) + 24*r+4 < L*r*b
    assert 128*r+2 + 16*K*r*b + 16*b+1 + 64*b < r*r
    print("parameter comparisons at r=2^128 PASS")


def local(q):
    # Two independent selectors per direction, with k=4,...,7.
    K, L = 4, 1
    records = []
    for k in range(K, 2*K):
        for z in range(q**k):
            k0 = K + 2 * ((z//q**L % q) % (K//2))
            if k == k0 + ((z // q**(k0-1) % q) % 2):
                records.append((k, 0, z))
                if z % q == 0:
                    records.append((k, 1, z))
    # Each full direction has a unique containing record.
    max_k = 2*K-1
    seen = [bytearray(q**max_k) for _ in (0, 1)]
    for k, chart, z in records:
        for x in range(z, q**max_k, q**k):
            assert not seen[chart][x]
            seen[chart][x] = 1
    assert sum(seen[0]) == q**max_k and sum(seen[1]) == q**(max_k-1)
    # Binomial count at all matching depths.
    small = Counter()
    large = Counter()
    n_match = 0
    for i in range(-3, 4):
        for j in range(-3, 4):
            if gcd(i, j) != 1:
                continue
            small.clear()
            large.clear()
            for k, chart, z in records:
                a, b = (i*z+j, q**k) if chart == 0 else (i+j*z, q**k)
                e = b // gcd(a, b)
                (small if b//e <= q**L else large)[e] += 1
                n_match += 1
            assert all(K*n <= 4*(L+1)*e for e, n in small.items())
            assert all(n <= 2*e for e, n in large.items())
    # Project the full local tensor at every exponent t, including collapse.
    ratios = []
    for t in range(2*K):
        hist = Counter()
        for k, chart, z in records:
            if k <= t:
                hist[0, 0, 0] += 1
            else:
                hist[k-t, chart, z % q**(k-t)] += 1
        bins = Counter()
        for (m, _, _), count in hist.items():
            bins[m] += count**2
        score = sum(F(sq, q**m - q**(m-1) if m else 1)
                    for m, sq in bins.items()) / q**(2*t)
        ratios.append(score)
        if t:
            assert score <= F(4, K)**2+F(q+1, q-1)*(1-F((q-1)**2, 4*q*q))
        else:
            assert score == F(q+1, q-1)
    print("q", q, "directions", sum(map(sum, seen)), "records", len(records),
          "W comparisons", n_match, "max R(t>0)", max(ratios[1:]), flush=True)


def patch():
    # All paired exponents on 5,7,11,13 after a common push, not just units.
    tests = 0
    for p in (5, 7, 11, 13):
        for q in (5, 7, 11, 13):
            if p >= q:
                continue
            for a in (1, 2):
                for b in (1, 2):
                    D = p**a*q**b
                    for d in (p**u*q**v for u in range(a+1) for v in range(b+1)):
                        for bound in (D//17, D//4, D-1):
                            hist = Counter(t % d for t in range(1, bound+1)
                                           if gcd(t, D) == 1)
                            assert max(hist.values(), default=0) <= 1+F(bound, d)
                            assert sum(n*n for n in hist.values()) <= bound*(1+F(bound, d))
                            tests += 1
    print("patch projections", tests, "PASS")


if __name__ == "__main__":
    outer()
    for prime in (3, 5, 7):
        local(prime)
    patch()
