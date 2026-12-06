#!/usr/bin/env python3
"""Exact controls for the A303656 second-moment partition and construction."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate, combinations, product
from math import gcd, isqrt


def powers(base, limit):
    values, power = [], 1
    while power <= limit:
        values.append(power)
        power *= base
    return values


def shifts(limit):
    return [(c, d, p+q) for (c, p), (d, q) in
            product(enumerate(powers(3, limit)), enumerate(powers(5, limit)))
            if p+q <= limit]


def square_counts(limit):
    counts = [0]*(limit+1)
    for b in range(isqrt(limit)+1):
        for a in range(min(b, isqrt(limit-b*b))+1):
            counts[a*a+b*b] += 1
    return counts


def literal_buckets(limit):
    """Directly enumerate canonical square pairs with the literal exponent labels."""
    buckets = defaultdict(list)
    e = list(product(enumerate(powers(3, limit)), enumerate(powers(5, limit))))
    for a in range(isqrt(limit)+1):
        for b in range(a, isqrt(limit-a*a)+1):
            for (c, p), (d, q) in e:
                n = a*a+b*b+p+q
                if n <= limit:
                    buckets[n].append((a, b, c, d))
    return buckets


def literal_partition(buckets, limit):
    totals = [0]*4
    for n in range(limit+1):
        for u, v in product(buckets[n], repeat=2):
            if u == v:
                category = 0
            elif u[2:] == v[2:]:
                category = 1
            elif 3**u[2]+5**u[3] == 3**v[2]+5**v[3]:
                category = 2
            else:
                category = 3
            totals[category] += 1
    return tuple(totals)


def correlation(counts, limit, s, t):
    return sum(counts[n-s]*counts[n-t] for n in range(max(s, t), limit+1))


def grouped_partition(limit):
    multiplicities = Counter(s for _, _, s in shifts(limit))
    counts = square_counts(limit)
    linear = list(accumulate(counts))
    quadratic = list(accumulate(v*v for v in counts))
    identical = sum(m*linear[limit-s] for s, m in multiplicities.items())
    same_label = sum(m*(quadratic[limit-s]-linear[limit-s])
                     for s, m in multiplicities.items())
    equal = sum(m*(m-1)*quadratic[limit-s] for s, m in multiplicities.items())
    distinct = sum(2*m*k*correlation(counts, limit, s, t)
                   for (s, m), (t, k) in combinations(multiplicities.items(), 2))
    return identical, same_label, equal, distinct


def check_partition():
    buckets = literal_buckets(256)
    expected = {7: (10, 0, 0, 10), 28: (81, 2, 2, 202), 29: (85, 4, 4, 210),
                64: (280, 34, 44, 1096), 128: (682, 118, 118, 3326),
                256: (1779, 462, 266, 12022)}
    for limit, parts in expected.items():
        assert grouped_partition(limit) == literal_partition(buckets, limit) == parts
        assert sum(parts) == sum(len(buckets[n])**2 for n in range(limit+1))
        print(f"PASS X={limit}: four moment parts {parts}")
    assert {(c, d) for c, d, s in shifts(28) if s == 28} == {(3, 0), (1, 2)}
    assert {(0, 0, 3, 0), (0, 0, 1, 2)} <= set(buckets[28])


def canonical(a, b):
    return tuple(sorted((abs(a), abs(b))))


def constructed_pairs(M, s, t):
    assert 0 <= s < t <= M*M//2 and (t-s) % 4 == 0
    h = (t-s)//4
    for x in range(1, M+1):
        for z in range(M//8+1, M+1):
            if gcd(x, z) != 1:
                continue
            y = h*pow(x, -1, z) % z if z > 1 else 0
            w = (x*y-h)//z
            assert x*y-z*w == h and -M <= w <= M
            yield canonical(x+y, z-w), canonical(x-y, z+w)


def even_c_family(M):
    return [(2*i, d, p+q) for (i, p), (d, q) in
            product(enumerate(powers(9, M*M//4)), enumerate(powers(5, M*M//4)))]


def check_construction():
    assert ((1, 2), (0, 1)) in set(constructed_pairs(5, 2, 6))
    for M in (8, 24, 48):
        limit = 9*M*M
        counts = square_counts(limit)
        family = even_c_family(M)
        subtotal, pairs = 0, 0
        for left, right in combinations(family, 2):
            if left[2] == right[2]:
                continue
            smaller, larger = sorted((left, right), key=lambda row: row[2])
            c1, d1, s = smaller
            c2, d2, t = larger
            witnesses = Counter(constructed_pairs(M, s, t))
            assert max(witnesses.values()) <= 64
            assert 8*sum(witnesses.values()) >= M*M
            assert 512*len(witnesses) >= M*M
            for (a, b), (u, v) in witnesses:
                N = a*a+b*b+3**c1+5**d1
                assert 0 <= a <= b and 0 <= u <= v
                assert N <= limit and N == u*u+v*v+3**c2+5**d2
            exact = correlation(counts, limit, s, t)
            sigma = sum((Fraction(1, d) for d in range(1, t-s+1) if (t-s) % d == 0),
                        Fraction(0))
            assert len(witnesses) <= exact <= 24*limit*sigma
            pairs += 2
            subtotal += 2*len(witnesses)
        histogram = Counter(s for _, _, s in family)
        assert pairs == len(family)**2-sum(m*m for m in histogram.values())
        print(f"PASS M={M}, X={limit}: {pairs} ordered distinct-shift label pairs, "
              f"{subtotal} constructed ordered witness pairs")


def valuation(n, p):
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def check_equal_shift_bounds():
    rows = defaultdict(list)
    for c, d, s in shifts(10**20):
        rows[s].append((c, d))
    collisions = 0
    for fibre in rows.values():
        for (c1, d1), (c2, d2) in combinations(sorted(fibre), 2):
            assert c1 < c2 and d2 < d1
            a, b = c2-c1, d1-d2
            exact_c = 0 if b % 2 else 1+valuation(b//2, 3)
            exact_d = 0 if a % 4 else 1+valuation(a//4, 5)
            assert (c1, d2) == (exact_c, exact_d)
            collisions += 1
    assert (3, 0) in rows[28] and (1, 2) in rows[28]
    assert valuation(5**(2*3**4)-1, 3) == 5
    assert valuation(3**(4*5**3)-1, 5) == 4
    print(f"PASS low-cross-exponent tests on {collisions} equal-shift collision and two higher lifts")


def main():
    if not __debug__:
        raise SystemExit("run without -O")
    check_partition()
    check_construction()
    check_equal_shift_bounds()


if __name__ == "__main__":
    main()
