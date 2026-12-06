#!/usr/bin/env python3
"""Exact grouped Brun weights on native empty-bin rows."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, factorial, gcd, isqrt, lcm, prod

V = 2**16
X, H = V**96, V**64
ANCHOR = 313


def split_primes(v):
    return [p for p in range(5, v + 1, 4)
            if all(p % t for t in range(2, isqrt(p) + 1))]


def bin_index(p):
    j = 0
    while p**(2**(j + 1)) <= V:
        j += 1
    return j


def crt(a, q, b, p):
    return a + q*((b - a)*pow(q, -1, p) % p)


def m_of(s, t, j):
    return s*s + t*t + (2 + j*s)**2 + (2 + j*t)**2 - 12


def native_row(j, empty_primes):
    z_class, mod = 0, 1
    for p, is_anchor in [(p, False) for p in empty_primes] + [(ANCHOR, True)]:
        residue = next(
            z for z in range(p)
            if ((m_of(11 + 216*z, 8 + 216*z, j)*
                 (m_of(11 + 216*z, 8 + 216*z, j) + 24)) % p == 0) == is_anchor
        )
        z_class = crt(z_class, mod, residue, p)
        mod *= p
    target = isqrt(X//(4*(1 + j*j)))
    z = (target - 11)//216
    z -= (z - z_class) % mod
    return 11 + 216*z, 8 + 216*z


def normalized_bin(primes, weights, deviates, cap, allowed):
    highest = max(allowed)
    coeff = [[0]*(highest + 1) for _ in range(cap + 1)]
    coeff[0][0] = 1
    denominator = 1
    for p in primes:
        t, h = weights[p], deviates.get(p, F(0))
        den = lcm(t.denominator, h.denominator)
        t_num, h_num = int(t*den), int(h*den)
        for a in range(cap, 0, -1):
            below = coeff[a - 1]
            for b in range(highest + 1):
                mixed = h_num*below[b - 1] if b else 0
                coeff[a][b] = den*coeff[a][b] + t_num*below[b] + mixed
        coeff[0][0] *= den
        denominator *= den
    upper = sum((-1)**a*sum(coeff[a][b] for b in allowed) for a in range(cap))
    boundary = sum(coeff[cap][b] for b in allowed)
    return upper, boundary, denominator


def grouped(bins, weights, all_deviates, anchors, occupancy, cache):
    factors = []
    for j, primes in bins.items():
        allowed = (1,) if j == 0 else tuple(range(occupancy + 1)) if j in (1, 2) else (0,)
        key = (j, frozenset(anchors) if j == 0 else frozenset(), allowed)
        if key not in cache:
            marked = anchors if j == 0 else primes if j in (1, 2) else ()
            deviates = {p: all_deviates[p] for p in marked}
            cache[key] = normalized_bin(primes, weights, deviates, 13 + 2*j, allowed)
        factors.append(cache[key])
    core = prod(U for U, _, _ in factors)
    correction = sum(W*prod(U for b, (U, _, _) in enumerate(factors) if b != a)
                     for a, (_, W, _) in enumerate(factors))
    return F(core - correction, prod(den for _, _, den in factors))


def bin_mass(primes, weights, occupancy):
    ratios = [weights[p]/(1 - weights[p]) for p in primes]
    return sum(sum(prod(choice) for choice in combinations(ratios, count))
               for count in range(occupancy + 1))


def centered_control(s, t, start, phase, p0, q0):
    primes = (ANCHOR, p0, q0)
    D = prod(primes)
    assert m_of(s, t, start) % 216 == phase
    roots = {p: sum(m_of(s % p, t % p, j)*(m_of(s % p, t % p, j) + 24) % p == 0
                    for j in range(p)) for p in primes}
    assert all(0 < r < p for p, r in roots.items())
    centered = 0
    for j in range(D):
        factors = []
        for p in primes:
            n = m_of(s % p, t % p, (start + 108*j) % p)
            factors.append(p*int(n*(n + 24) % p == 0) - roots[p])
        centered += prod(factors)
    assert centered == 0
    factors = []
    for p in primes:
        n = m_of(s % p, t % p, start % p)
        factors.append(p*int(n*(n + 24) % p == 0) - roots[p])
    assert factors[0] > 0 and factors[1] < 0 and factors[2] < 0


def check_native(phase, j, bins):
    empty = bins[1] + bins[2]
    s, t = native_row(j, empty)
    assert gcd(s, t) == 1 and 2*(s - t) == 6
    A = s*s + t*t
    x = F(2*(s + t), A)
    a0 = A + F(36, A) - 12
    m = m_of(s, t, j)
    assert m == a0 + A*(x + j)**2
    assert m % 216 == phase and m_of(s, t, -j) % 216 != phase
    assert F(X, 3) < m - H < m < X and a0 < m - 2*H
    x = F(2*(s + t), A)
    a0 = A + F(36, A) - 12
    square = A*(x + j)**2
    assert m == a0 + square
    assert int(square <= m - a0) - int(square <= m - H - a0) == 1
    assert int(square <= m + H - a0) - int(square <= m - a0) == 0
    start = m - F(H, 2) + F(1, 3)
    assert start < m <= start + H
    for branch, offset in product((-1, 1), (-1, 1)):
        assert abs(m_of(s, t, branch*(j + offset)) - m) > H

    primes = [p for group in bins.values() for p in group]
    weights, deviates, hits = {}, {}, set()
    for p in primes:
        R = 4 - 2*(A % p == 0) - ((A - 6) % p == 0) - ((A + 6) % p == 0)
        y = F(p + 1, 2*p - 1)
        n = m % p
        I = int(n*(n + 24) % p == 0)
        if I:
            hits.add(p)
        weights[p] = y*F(R, p)
        deviates[p] = y*(I - F(R, p))
    assert ANCHOR in hits and hits.isdisjoint(empty)

    relative_error = F(0)
    for j0, primes_in_bin in bins.items():
        total = sum(weights[p] for p in primes_in_bin)
        assert total < 1
        up = F(ceil(1024*total), 1024)
        assert up < 1
        relative_error += up**(11 + 2*j0)/(factorial(11 + 2*j0)*(1 - up))
    assert relative_error < F(1, 100)

    dyad = {p for p in bins[0] if 300 <= p < 600}
    hits_in_dyad = dyad & hits
    assert ANCHOR in hits_in_dyad and dyad - hits_in_dyad
    Qbase = prod(1 - u for u in weights.values())*deviates[ANCHOR]/(1 - weights[ANCHOR])
    previous = F(0)
    cache = {}
    for occupancy in (0, 1, 2):
        chosen = grouped(bins, weights, deviates, {ANCHOR}, occupancy, cache)
        expected_mass = bin_mass(bins[1], weights, occupancy)*bin_mass(bins[2], weights, occupancy)
        assert chosen < 0 and Qbase*expected_mass/2 < -chosen < 2*Qbase*expected_mass
        assert -chosen > previous
        previous = -chosen
        hit_part = grouped(bins, weights, deviates, hits_in_dyad, occupancy, cache)
        miss_part = grouped(bins, weights, deviates, dyad - hits_in_dyad, occupancy, cache)
        all_part = grouped(bins, weights, deviates, dyad, occupancy, cache)
        assert hit_part < 0 < miss_part and all_part == hit_part + miss_part < 0
        assert miss_part < -hit_part/5
    centered_control(s, t, j, phase, bins[1][0], bins[2][0])
    print(f"phase {phase}: two actual empty bins, negative anchor dyad, both cut conventions and exact CRT centering")


def main():
    bins = defaultdict(list)
    for p in split_primes(V):
        bins[bin_index(p)].append(p)
    check_native(73, 46, bins)
    check_native(181, 100, bins)
    print("PASS: grouped original bin corrections; singleton and double occupancy amplify the native row")


if __name__ == "__main__":
    main()
