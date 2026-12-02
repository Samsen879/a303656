#!/usr/bin/env python3
"""Exact matched cuts, frozen marked coefficient and across-row real integrals."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from itertools import combinations
from math import ceil, floor, gcd, isqrt, prod

V = 337
X, H = V**96, V**64
PRIMES = (5, 13, 29)
D = prod(PRIMES)


def split_primes(v):
    return [p for p in range(5, v + 1, 4)
            if all(p % t for t in range(2, isqrt(p) + 1))]


def bin_index(p):
    assert p <= V
    index = 0
    while p**(2**(index + 1)) <= V:
        index += 1
    assert p**(2**index) <= V < p**(2**(index + 1))
    return index


def subsets(items):
    for length in range(len(items) + 1):
        yield from combinations(items, length)


def crt(a, q, b, p):
    return a + q*((b - a)*pow(q, -1, p) % p)


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    def __post_init__(self):
        assert (self.s % 216, self.t % 216) == (11, 8)
        assert gcd(self.s, self.t) == 1 and 2*(self.s - self.t) == 6

    @cached_property
    def A(self):
        return self.s**2 + self.t**2

    @cached_property
    def x(self):
        return F(2*(self.s + self.t), self.A)

    @cached_property
    def a0(self):
        return self.A + F(36, self.A) - 12

    def m(self, j):
        return self.A + (2 + j*self.s)**2 + (2 + j*self.t)**2 - 12

    def residue(self, j, modulus):
        s, t = self.s % modulus, self.t % modulus
        return (s*s + t*t + (2 + j*s)**2 + (2 + j*t)**2 - 12) % modulus

    def roots(self, prime):
        return [j for j in range(prime)
                if self.residue(j, prime)*(self.residue(j, prime) + 24) % prime == 0]

    def disk(self, j, endpoint):
        return self.A*(self.x + j)**2 <= endpoint - self.a0


def elementary(values, max_order):
    e = [F(1)] + [F(0)]*max_order
    for t in values:
        for a in range(max_order, 0, -1):
            e[a] += t*e[a - 1]
    return e


def original_bruns(bins, weight):
    upper, boundary = {}, {}
    for index, primes in bins.items():
        cap = 13 + 2*index
        e = elementary((weight[p] for p in primes), cap)
        upper[index] = sum((-1)**a*e[a] for a in range(cap))
        boundary[index] = e[cap]
    return prod(upper.values()) - sum(
        boundary[index]*prod(value for i, value in upper.items() if i != index)
        for index in bins
    )


def shifted_bruns(bins, weight, marked):
    upper, boundary = {}, {}
    for index, primes in bins.items():
        count = len(set(primes) & marked)
        cap = 13 + 2*index - count
        if cap < 0:
            return F(0)
        e = elementary((weight[p] for p in primes if p not in marked), cap)
        upper[index] = (-1)**count*sum((-1)**a*e[a] for a in range(cap))
        boundary[index] = e[cap]
    return prod(upper.values()) - sum(
        boundary[index]*prod(value for i, value in upper.items() if i != index)
        for index in bins
    )


def choose_top_class(p, j, match):
    for z in range(p):
        s, t = (11 + 216*z) % p, (8 + 216*z) % p
        m = (s*s + t*t + (2 + j*s)**2 + (2 + j*t)**2 - 12) % p
        if match(m):
            return z
    raise AssertionError("no native residue")


def planted_rows(j):
    cls, modulus = 0, 1
    for p in PRIMES:
        condition = (lambda m: m == 0) if p == 29 else (lambda m: m*(m + 24) % p != 0)
        cls = crt(cls, modulus, choose_top_class(p, j, condition), p)
        modulus *= p
    root = next(z for z in range(37)
                if ((11 + 216*z)**2 + (8 + 216*z)**2) % 37 == 0)
    cls = crt(cls, modulus, root, 37)
    modulus *= 37
    target = isqrt(X//(4*(1 + j*j)))
    z = (target - 11)//216
    z -= (z - cls) % modulus
    return [Row(11 + 216*u, 8 + 216*u) for u in (z - modulus, z, z + modulus)]


def root_count(row, p):
    return 4 - 2*(row.A % p == 0) - ((row.A - 6) % p == 0) - ((row.A + 6) % p == 0)


def actual_and_frozen(row, bins):
    all_primes = [p for group in bins.values() for p in group]
    marked = set(PRIMES)
    actual = {p: F((p + 1)*root_count(row, p), (2*p - 1)*p) for p in all_primes}
    frozen = {p: (t if p <= 17 else F(4*(p + 1), (2*p - 1)*p)) for p, t in actual.items()}
    assert all(root_count(row, p) == len(row.roots(p)) for p in all_primes)
    true_value = shifted_bruns(bins, actual, marked)
    unmarked = {p: t for p, t in actual.items() if p not in marked}
    direct = sum(
        (-1)**(len(marked) - len(mask))*original_bruns(
            bins, unmarked | {p: F(int(p in mask)) for p in marked}
        )
        for mask in subsets(PRIMES)
    )
    assert true_value == direct
    frozen_value = shifted_bruns(bins, frozen, marked)
    hybrid = frozen.copy()
    change = F(0)
    for p in all_primes:
        if p in marked or actual[p] == frozen[p]:
            continue
        delta = actual[p] - frozen[p]
        change += delta*shifted_bruns(bins, hybrid, marked | {p})
        hybrid[p] = actual[p]
    assert 37 not in marked and actual[37] != frozen[37]
    assert true_value < 0 and true_value != frozen_value
    assert true_value - frozen_value == change
    return true_value


def centered(row, j):
    return prod(F(int(row.m(j)*(row.m(j) + 24) % p == 0)) - F(root_count(row, p), p)
                for p in PRIMES)


def matched_count(row, j, phase):
    lower, upper = F(j) - F(1, 3), F(j) + F(7, 3)
    phase_classes = [t for t in range(216) if row.m(t) % 216 == phase]
    assert len(phase_classes) == 2*sum(t < 108 for t in phase_classes)
    exact = volume = unmatched = F(0)
    for surviving in subsets(PRIMES):
        r = prod(surviving)
        modulus, keep = 216, phase_classes
        for p in surviving:
            keep = [crt(t, modulus, v, p) for t in keep for v in row.roots(p)]
            modulus *= p
        assert modulus == 216*r
        omitted = [p for p in PRIMES if p not in surviving]
        factor = (-1)**len(omitted)*prod(F(root_count(row, p), p) for p in omitted)
        assert len(keep) == len(phase_classes)*prod(root_count(row, p) for p in surviving)
        exact += factor*sum(floor((upper - t)/modulus) - ceil((lower - t)/modulus) + 1 for t in keep)
        volume += factor*len(keep)*(upper - lower)/modulus
        # Perturb just the full-survivor projection by one third.
        extra = F(1, 3) if r == D else F(0)
        unmatched += factor*len(keep)*(upper - lower + extra)/modulus
    direct = sum(centered(row, t) for t in range(ceil(lower), floor(upper) + 1)
                 if row.m(t) % 216 == phase)
    assert exact == direct and volume == 0 and exact > 0
    assert unmatched == F(len(phase_classes)*prod(root_count(row, p) for p in PRIMES), 3*216*D) > 0


def interval_length(U, V, m, a0, width):
    return max(F(0), min(V, m) - max(U, m - width, a0 + width))


def exact_integrals(records, U, V, width):
    breaks = {U, V}
    for m, a0, _ in records:
        breaks.update(point for point in (m, m - width, a0 + width) if U < point < V)
    points = sorted(breaks)
    first = second = F(0)
    for a, b in zip(points, points[1:]):
        Z = F(a + b, 2)
        value = sum(weight for m, a0, weight in records if a0 <= Z - width and Z < m <= Z + width)
        first += (b - a)*value
        second += (b - a)*value**2
    direct_first = sum(weight*interval_length(U, V, m, a0, width) for m, a0, weight in records)
    direct_second = sum(
        w1*w2*max(F(0), min(V, m1, m2) - max(U, m1 - width, m2 - width, a1 + width, a2 + width))
        for m1, a1, w1 in records for m2, a2, w2 in records
    )
    assert first == direct_first and second == direct_second
    return first, second


def check_fixture(phase, j, bins):
    rows = planted_rows(j)
    records = []
    marked_weight = prod(F(p + 1, 2*p - 1) for p in PRIMES)
    center = rows[1].m(j)
    for row in rows:
        m = row.m(j)
        assert m % 216 == phase and row.m(-j) % 216 != phase
        assert m % 29 == 0 and all(m*(m + 24) % p for p in (5, 13))
        assert abs(m - center) < H/10 and row.a0 < m - 2*H
        actual = actual_and_frozen(row, bins)
        matched_count(row, j, phase)
        weight = marked_weight*actual*centered(row, j)
        assert weight < 0
        assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
        assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
        records.append((m, row.a0, weight))
    U, V1 = center - 2*H + F(1, 3), center + 2*H + F(1, 7)
    assert F(X, 3) < U < V1 < X
    first, second = exact_integrals(records, U, V1, H)
    assert first < 0 < second
    # A native shift whose admissible range in Z is shortened by the
    # bulk condition; this fixture only tests exact integration algebra.
    m, a0, weight = records[1]
    width = 2*(m - a0)/3
    assert interval_length(m - width, m + width, m, a0, width) == width/2
    exact_integrals([(m, a0, weight)], m - width, m + width, width)
    print(f"phase {phase}: three planted rows, signed extraction and freezing, matched zero and unmatched defect, exact real first and second integrals")


def main():
    bins = defaultdict(list)
    for p in split_primes(V):
        bins[bin_index(p)].append(p)
    check_fixture(73, 46, bins)
    check_fixture(181, 100, bins)
    print("PASS: actual signed weights, centered cuts, native overlaps, bulk clipping and both atoms")


if __name__ == "__main__":
    main()
