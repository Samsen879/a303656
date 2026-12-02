#!/usr/bin/env python3
"""Exact finite controls for the A303656 first moment."""

from itertools import accumulate, product
from math import isqrt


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


def disk(t):
    radius = isqrt(t)
    return sum(2*isqrt(t-a*a)+1 for a in range(-radius, radius+1))


def sector(t):
    value, remainder = divmod(disk(t)+4*(isqrt(t)+isqrt(t//2))+7, 8)
    assert remainder == 0
    return value


def literal_histogram(limit):
    counts = [0]*(limit+1)
    exponents = list(product(powers(3, limit), powers(5, limit)))
    for a in range(isqrt(limit)+1):
        for b in range(a, isqrt(limit-a*a)+1):
            for p, q in exponents:
                value = a*a+b*b+p+q
                if value <= limit:
                    counts[value] += 1
    return counts


def tail(base, length, threshold):
    first, power = 0, 1
    while first < length and power <= threshold:
        first, power = first+1, base*power
    return (base**length-power)//(base-1)-(length-first)*threshold


def linear_weight(limit):
    p, q = powers(3, limit), powers(5, limit)
    m, n = len(p), len(q)
    a, b = p[-1], q[-1]
    return (limit*m*n-n*((3**m-1)//2)-m*((5**n-1)//4)
            +tail(5, n, limit-a)+tail(3, m, limit-b)-max(0, a+b-limit))


def main():
    if not __debug__:
        raise SystemExit("run without -O")
    for t in range(80):
        literal = sum(a*a+b*b <= t
                      for b in range(isqrt(t)+1) for a in range(b+1))
        assert sector(t) == literal
    print("PASS origin, axes, diagonal and interior on 80 exact disks")

    counts = literal_histogram(256)
    for limit, count in enumerate(accumulate(counts)):
        assert sum(sector(limit-s) for _, _, s in shifts(limit)) == count
    assert counts[28] == 6 and sum(counts[:29]) == 81 and sum(counts) == 1779
    assert sorted((c, d) for c, d, s in shifts(28) if s == 28) == [(1, 2), (3, 0)]
    for limit, loss in ((28, 1), (29, 2)):
        values = [s for _, _, s in shifts(limit)]
        assert (sum(sector(limit-s) for s in values)
                -sum(sector(limit-s) for s in set(values))) == loss
    print("PASS literal prefixes 0 through 256; deduplication loses 1 and 2 at 28 and 29")

    boundaries = [3**30, 5**20, 3**30+5**20]
    for limit in (*range(1, 257), *(x+d for x in boundaries for d in (-1, 0, 1))):
        assert linear_weight(limit) == sum(limit-s for _, _, s in shifts(limit))
    print("PASS exact top-row and top-column correction at 265 cutoffs")


if __name__ == "__main__":
    main()
