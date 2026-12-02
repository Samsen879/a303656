#!/usr/bin/env python3
"""Exact controls for the multiplicity-weighted A303656 divisor average."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod


def powers(base, limit):
    values, p = [], 1
    while p <= limit:
        values.append(p)
        p *= base
    return values


def labels(limit):
    return [(c, d, x+y) for (c, x), (d, y) in
            product(enumerate(powers(3, limit)), enumerate(powers(5, limit)))
            if x+y <= limit]


def strip(base, modulus):
    exponent = 0
    while modulus % base == 0:
        modulus //= base
        exponent += 1
    return exponent, modulus


def order(base, modulus):
    assert gcd(base, modulus) == 1
    if modulus == 1:
        return 1
    value, period = base % modulus, 1
    while value != 1:
        value, period = value*base % modulus, period+1
    return period


def cycle(base, modulus):
    onset, inner = strip(base, modulus)
    return [pow(base, onset+i, modulus) for i in range(order(base, inner))]


def coincidences(counts):
    return sum(v*v for v in counts.values())


def local_collision(modulus):
    left, right = cycle(3, modulus), cycle(5, modulus)
    counts = Counter((u+v) % modulus for u, v in product(left, right))
    return Fraction(coincidences(counts), (len(left)*len(right))**2)


def sigma_inverse(n):
    assert n > 0
    total = Fraction(0)
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            total += Fraction(1, d)
            if d*d != n:
                total += Fraction(d, n)
    return total


def direct_weight(values):
    return sum((sigma_inverse(abs(s-t)) for s, t in product(values, repeat=2)
                if s != t), Fraction(0))


def divisor_weight(limit, values):
    equal = coincidences(Counter(values))
    result = Fraction(0)
    for modulus in range(1, limit+1):
        collision = coincidences(Counter(s % modulus for s in values))
        result += Fraction(collision-equal, modulus)
    return result


def check_label_counts():
    for limit in (28, 29, 64, 256, 1024):
        rows = labels(limit)
        values = [s for _, _, s in rows]
        count, b = len(rows), len(powers(5, limit))
        value = direct_weight(values)
        assert value == divisor_weight(limit, values)
        for m in range(1, min(limit, 150)+1):
            q = strip(3, m)[1]
            period = order(3, q)
            congruent = coincidences(Counter(s % m for s in values))
            assert congruent <= Fraction(count**2, period)+count*b
        if limit == 28:
            assert {(c, d) for c, d, s in rows if s == 28} == {(3, 0), (1, 2)}
            assert (count, coincidences(Counter(values)), value) == (
                9, 11, Fraction(15861269, 120120))
            assert direct_weight(sorted(set(values))) < value
        if limit == 64:
            assert value == Fraction(132768606023, 524924400)
        print(f"PASS X={limit}: {count} labels, exact divisor expansion and axis bounds")


def check_local_counts():
    for m in (1, 2, 3, 4, 5, 7, 9, 12, 15, 20, 21, 25, 27, 45, 49, 75):
        c0, d0 = strip(3, m)[0], strip(5, m)[0]
        u, v = 2*len(cycle(3, m)), 3*len(cycle(5, m))
        counts = Counter((pow(3, c, m)+pow(5, d, m)) % m
                         for c, d in product(range(c0, c0+u), range(d0, d0+v)))
        assert local_collision(m) == Fraction(coincidences(counts), (u*v)**2)
    assert [local_collision(m) for m in (1, 2, 3, 5, 7, 21)] == [
        Fraction(1), Fraction(1), Fraction(1, 2), Fraction(1, 4),
        Fraction(31, 216), Fraction(2, 27)]
    assert local_collision(21) != local_collision(3)*local_collision(7)
    print("PASS exact local cycles; kappa(21)=2/27 versus product 31/432")


def check_order_grouping():
    for height in (1, 3, 8, 16):
        modulus_product = prod(3**j-1 for j in range(1, height+1))
        for q in range(1, 200):
            if gcd(q, 3) == 1 and order(3, q) <= height:
                assert modulus_product % q == 0
    assert Fraction(3, 2)*1118*3**6+10 < 1300000
    assert 24*1300000+160 < 32000000
    print("PASS order grouping at four heights and effective bound arithmetic")


def check_witness_counts():
    for limit in (28, 64, 256):
        values = [s for _, _, s in labels(limit)]
        multiplicities = Counter(values)
        counts = [0]*(limit+1)
        for a in range(isqrt(limit)+1):
            for b in range(a, isqrt(limit-a*a)+1):
                counts[a*a+b*b] += 1
        literal = [sum(counts[n-s] for s in values if s <= n)
                   for n in range(limit+1)]
        total = sum(v*v for v in literal)
        equal = sum(m*m*sum(v*v for v in counts[:limit-s+1])
                    for s, m in multiplicities.items())
        assert total-equal <= 24*limit*divisor_weight(limit, values)
        assert 240*sum(literal) >= 7*limit*len(values)
        support = sum(v != 0 for v in literal)
        assert sum(literal)**2 <= support*total
        print(f"PASS X={limit}: {support} represented inputs and second moment {total}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    check_label_counts()
    check_local_counts()
    check_order_grouping()
    check_witness_counts()
