#!/usr/bin/env python3
"""Exact growing-rank native fixture in the original Brun bins."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from itertools import combinations, product
from math import comb, gcd, isqrt, prod

V = 2**15
X, H = V**96, V**64
MARKED = (5, 13, 17, 29, 37, 41, 257)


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


def scaled_elementary(values, cap):
    coefficients = [1] + [0]*cap
    denominator = 1
    for value in values:
        a, b = value.numerator, value.denominator
        for j in range(cap, 0, -1):
            coefficients[j] = b*coefficients[j] + a*coefficients[j - 1]
        coefficients[0] *= b
        denominator *= b
    return coefficients, denominator


def coefficient_controls(bins, weights, marks):
    shifted = []
    Boolean_tables = []
    for index, primes in bins.items():
        cap = 13 + 2*index
        s = len(set(primes) & marks)
        e, _ = scaled_elementary((weights[p] for p in primes if p not in marks), cap)
        l = cap - s
        shifted.append(((-1)**s*sum((-1)**a*e[a] for a in range(l)), e[l]) if l >= 0 else (0, 0))
        table = []
        for t in range(s + 1):
            # Evaluate the unextracted original bin with t of its marked
            # coordinates set to one and every other marked coordinate zero.
            table.append(((-1)**(s - t)*comb(s, t),
                          sum((-1)**a*e[a] for a in range(cap)), e[cap]))
            for a in range(cap, 0, -1):
                e[a] += e[a - 1]
        Boolean_tables.append(table)

    def evaluate(pairs):
        return prod(U for U, _ in pairs) - sum(
            V*prod(U for b, (U, _) in enumerate(pairs) if b != a)
            for a, (_, V) in enumerate(pairs)
        )

    # All values use the same omitted-variable denominators. Compare
    # the integer numerators by finite differences of the original polynomial.
    extracted = evaluate(shifted)
    original = 0
    for cube in product(*Boolean_tables):
        original += prod(sign for sign, _, _ in cube)*evaluate([(U, W) for _, U, W in cube])
    assert original == extracted
    return extracted


def check_bins(row):
    bins = defaultdict(list)
    for p in split_primes(V):
        bins[bin_index(p)].append(p)
    weights = {}
    for p in split_primes(V):
        R = 4 - 2*(row.A % p == 0) - ((row.A - 6) % p == 0) - ((row.A + 6) % p == 0)
        weights[p] = F((p + 1)*R, (2*p - 1)*p)
        if p in MARKED or p in (bins[bin_index(p)][0], bins[bin_index(p)][-1]):
            true_roots = [j for j in range(p)
                          if row.residue(j, p)*(row.residue(j, p) + 24) % p == 0]
            assert R == len(true_roots)
    occupancy = Counter(bin_index(p) for p in MARKED)
    assert occupancy == {0: 1, 1: 4, 2: 2} and 256 <= 257 < 512
    for j, s in occupancy.items():
        assert s < 13 + 2*j
        if j:
            assert (j + 1).bit_length() <= s <= j + 12
    assert coefficient_controls(bins, weights, set(MARKED)) != 0
    assert coefficient_controls(bins, weights, set(bins[0][:13])) < 0
    assert coefficient_controls(bins, weights, set(bins[0][:14])) == 0
    print("original v=32768 bins: rank-seven extraction and exact cap/over-cap finite differences")


def native_fixture(phase, first_offset):
    seed = Row(11, 8)
    j, period = (46 if phase == 73 else 100), 108
    offsets = {}
    for index, p in enumerate(MARKED):
        offset = (first_offset + 24*index) % 48
        offsets[p] = offset
        root = next(t for t in range(p) if (seed.residue(t, p) + offset) % p == 0)
        j = crt(j, period, root, p)
        period *= p
    j += 3*period
    modulus = prod(MARKED)
    target = isqrt(X//(4*(1 + j*j)))
    z = (target - 11)//216
    z -= z % modulus
    row = Row(11 + 216*z, 8 + 216*z)
    m = row.m(j)
    assert m % 216 == phase and F(X, 3) < m - H < m < X
    assert all((m + offset) % p == 0 for p, offset in offsets.items())
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
    for Z in (m - H, m):
        assert row.a0 <= Z - H
        for endpoint in (Z, Z + H):
            # G>5, so this even puts the 1/108 projection on the plateau.
            assert 400*row.A*(endpoint - row.a0) > F(H**2, 108**2)
    return row, j


def check_survivors(row, j, phase):
    m = row.m(j)
    D = prod(MARKED)
    roots = {p: [t for t in range(p) if row.residue(t, p)*(row.residue(t, p) + 24) % p == 0]
             for p in MARKED}
    K = sum(row.residue(t, 216) == phase for t in range(108))

    def lattice(primes):
        marks, period = [j % 108], 108
        for p in primes:
            marks = [crt(a, period, c, p) for a, c in product(marks, roots[p])]
            period *= p
        return marks, period

    full, whole_period = lattice(MARKED)
    means = []
    for kept in subsets(MARKED):
        r = prod(kept)
        a = gcd(m, r)
        b = r//a
        assert (m + 24) % b == 0
        m0 = m % r
        assert m0 % a == (m0 + 24) % b == 0
        c1, c2 = m0//a, (m0 + 24)//b
        assert gcd(b, c1) == gcd(a, c2) == 1 and b*c2 - a*c1 == 24

        marks, period = lattice(kept)
        omitted = [p for p in MARKED if p not in kept]
        lifts = prod(len(roots[p]) for p in omitted)
        projection = Counter(t % period for t in full)
        assert set(projection) == set(marks) and all(size == lifts for size in projection.values())
        means.append(F((-1)**len(omitted)*K*lifts*len(marks), whole_period))
    assert len(means) == 128 and all(means) and sum(means) == 0
    print(f"phase {phase}: actual rank-seven CRT lifts, 128 zero terms, both literal atoms")


def main():
    assert 3**4 < V < F(5, 2)**12 and 96*4 > 3**5
    assert prod(MARKED) <= V**15
    for phase, start in ((73, 0), (181, 24)):
        row, j = native_fixture(phase, start)
        if phase == 73:
            check_bins(row)
        check_survivors(row, j, phase)
    print("PASS: native growing-rank family, signed cap correction and endpoint-wise zero cancellation")


if __name__ == "__main__":
    main()
