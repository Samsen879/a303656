#!/usr/bin/env python3
"""Exact native cross-row overlaps and original signed Brun coefficients."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

V = 337
X, H, DELTA = V**96, V**64, V**84
PRIMES = tuple(p for p in range(5, V+1, 4)
               if all(p % d for d in range(2, isqrt(p)+1)))
ANCHORS = tuple(p for p in PRIMES if 29 <= p < 58)


def bin_index(p):
    index = 0
    while p**(2**(index+1)) <= V:
        index += 1
    return index


BINS = defaultdict(list)
for prime in PRIMES:
    BINS[bin_index(prime)].append(prime)
LATER = tuple(BINS[1])


def norm(z, j):
    s, t = 11+216*z, 8+216*z
    return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12


def pin_progression(j):
    base, step = 0, 1
    for p in (*ANCHORS, *LATER, 61):
        if p == 61:
            chosen = next(z for z in range(p)
                          if ((11+216*z)**2+(8+216*z)**2) % p == 0)
        else:
            chosen = next(z for z in range(p)
                          if (norm(z, j)*(norm(z, j)+24) % p == 0) == (p == 29))
        base += step*((chosen-base)*pow(step, -1, p) % p)
        step *= p
    return base, step


def row_below(base, step, j, target):
    low, high = 0, 1
    assert norm(base, j) <= target
    while norm(base+high*step, j) <= target:
        high *= 2
    while high-low > 1:
        mid = (low+high)//2
        if norm(base+mid*step, j) <= target:
            low = mid
        else:
            high = mid
    return base+low*step


def elementary(values, cap):
    result = [F(1)]+[F(0)]*cap
    for value in values:
        for i in range(cap, 0, -1):
            result[i] += value*result[i-1]
    return result


def marked_bruns(marks, optional):
    upper, correction = {}, {}
    for bin_no, primes in BINS.items():
        mark_count = len(marks.intersection(primes))
        cap = 13+2*bin_no-mark_count
        if cap < 0:
            return F(0)
        coeffs = elementary((optional[p] for p in primes if p not in marks), cap)
        upper[bin_no] = sum((-1)**(i+mark_count)*coeffs[i] for i in range(cap))
        correction[bin_no] = coeffs[cap]
    return prod(upper.values()) - sum(
        correction[j]*prod(value for b, value in upper.items() if b != j)
        for j in BINS
    )


def all_subsets(items):
    for size in range(len(items)+1):
        yield from combinations(items, size)


def native(phase, z, j):
    s, t = 11+216*z, 8+216*z
    c, b = 2+j*s, 2+j*t
    a, m = s*s+t*t, norm(z, j)
    assert gcd(s, t) == 1 and s*b-t*c == 6
    assert (s-b)**2+(t+c)**2 == m and (s+b)**2+(t-c)**2 == m+24
    assert m % 216 == phase and norm(z, -j) % 216 != phase

    roots = {p: sum(norm(z, k)*(norm(z, k)+24) % p == 0 for k in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1, 2*p-1) for p in PRIMES}
    mean = {p: F(roots[p], p) for p in PRIMES}
    hit = {p: int(m*(m+24) % p == 0) for p in PRIMES}
    optional = {p: y[p]*mean[p] for p in PRIMES}
    assert roots[61] == 2 and hit[29] and not any(hit[p] for p in (*ANCHORS[1:], *LATER))
    total = F(0)
    for anchor in ANCHORS:
        for later in all_subsets(LATER):
            if len(later) > 2:
                continue
            marks = (anchor, *later)
            bruns = marked_bruns(set(marks), optional)
            centered = prod(hit[p]-mean[p] for p in marks)
            projections = sum(
                (-1)**len(omitted)*prod(mean[p] for p in omitted)
                *prod(hit[p] for p in marks if p not in omitted)
                for omitted in all_subsets(marks)
            )
            assert centered == projections
            term = prod(y[p] for p in marks)*bruns*centered
            assert (term < 0) == (anchor == 29)
            total += term
    assert total < 0

    a0 = a+F(36, a)-12
    displacement = F((s*c+t*b)**2, a)
    assert displacement == m-a0
    assert displacement <= m-a0 and displacement > m-H-a0
    assert int(displacement <= m+H-a0)-int(displacement <= m-a0) == 0
    assert int(displacement <= m-a0)-int(displacement <= m-H-a0) == 1
    return a, m, a0, total


def interval(u, v, record):
    _, m, a0, _ = record
    return max(u, m-H, a0+H), min(v, m)


def covariances(u, v, left, right):
    li, ri = interval(u, v, left), interval(u, v, right)
    length, pair_length = v-u, max(0, min(li[1], ri[1])-max(li[0], ri[0]))
    w1, w2 = left[3], right[3]
    direct_mean1 = direct_mean2 = direct_product = F(0)
    points = sorted({u, v, *li, *ri})
    for lo, hi in zip(points, points[1:]):
        start = F(lo+hi, 2)
        f1 = w1*int(li[0] <= start < li[1])
        f2 = w2*int(ri[0] <= start < ri[1])
        direct_mean1 += (hi-lo)*f1/length
        direct_mean2 += (hi-lo)*f2/length
        direct_product += (hi-lo)*f1*f2/length
    expected = w1*w2*(pair_length/length - (li[1]-li[0])*(ri[1]-ri[0])/length**2)
    observed = direct_product-direct_mean1*direct_mean2
    assert observed == expected
    return observed, pair_length


def check_phase(phase):
    j = {73: 46, 181: 100}[phase]
    base, step = pin_progression(j)
    z1 = row_below(base, step, j, X//2)
    m1 = norm(z1, j)
    z2 = row_below(base, step, j, m1+H//2)
    z3 = row_below(base, step, j, m1+3*H//2)
    left, middle, far = [native(phase, z, j) for z in (z1, z2, z3)]
    assert left[0] < middle[0] < far[0]
    distance = middle[1]-m1
    assert F(H, 4) < distance < 3*F(H, 4)
    assert F(49, 100)*H < distance <= F(1, 2)*H
    assert far[1]-m1 > H

    u, v = m1-F(DELTA, 2)+F(1, 7), m1+F(DELTA, 2)+F(1, 11)
    assert F(X, 3) < u < v < X
    for record in (left, middle, far):
        assert record[2]+H < u < record[1]-H < record[1] < v
    positive, overlap = covariances(u, v, left, middle)
    negative, empty = covariances(u, v, left, far)
    assert overlap == H-distance and empty == 0
    assert positive > 0 > negative
    print(f'phase {phase}: distinct half-window pair positive, disjoint pair negative, both atoms')


check_phase(73)
check_phase(181)
print('PASS: native overlap covariance and original signed Brun projections')
