#!/usr/bin/env python3
"""Exact original-bin extraction and native rank-three controls."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from itertools import combinations, product
from math import ceil, gcd, isqrt, prod

V = 337
X, H = V**96, V**64
MARK_SETS = ((5, 13, 29), (29, 37, 41))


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


def original_monomial(marked):
    counts = Counter(bin_index(p) for p in marked)
    at_cap = [i for i, count in counts.items() if count == 13 + 2*i]
    if any(count > 13 + 2*i for i, count in counts.items()) or len(at_cap) > 1:
        return 0
    if at_cap:
        return -(-1)**(len(marked) - counts[at_cap[0]])
    return (-1)**len(marked)


def check_bruns(row, primes):
    marked = set(primes)
    bins = defaultdict(list)
    all_primes = split_primes(V)
    for p in all_primes:
        bins[bin_index(p)].append(p)
    weight = {p: F((p + 1)*len(row.roots(p)), (2*p - 1)*p) for p in all_primes}
    shifted = shifted_bruns(bins, weight, marked)
    unmarked_weight = {p: t for p, t in weight.items() if p not in marked}

    from_original = F(0)
    for mask in subsets(primes):
        fixed = {p: F(int(p in mask)) for p in primes}
        from_original += (-1)**(len(primes) - len(mask))*original_bruns(bins, unmarked_weight | fixed)
    assert shifted == from_original and shifted < 0
    assert shifted != -prod(1 - t for t in unmarked_weight.values())

    cap_needed = 13 - len(marked.intersection(bins[0]))
    others = [p for p in bins[0] if p not in marked]
    at_cap = marked | set(others[:cap_needed])
    over_cap = at_cap | {others[cap_needed]}
    assert original_monomial(at_cap) == (-1)**len(at_cap)
    assert original_monomial(over_cap) == 0
    print(f"original bins for {primes}: {[bin_index(p) for p in primes]}; finite differences, cap and over-cap checks")


def native(primes, phase, offsets):
    D = prod(primes)
    seed = Row(11, 8)
    j, period = (46 if phase == 73 else 100), 108
    for p, offset in zip(primes, offsets):
        local = next(z for z in range(p) if (seed.residue(z, p) + offset) % p == 0)
        j = crt(j, period, local, p)
        period *= p
    j += 3*period
    target_s = isqrt(X//(4*(1 + j*j)))
    z = (target_s - 11)//216
    z -= z % D
    row = Row(11 + 216*z, 8 + 216*z)
    m = row.m(j)
    assert m % 216 == phase and F(X, 3) < m - H < m < X
    assert all((m + off) % p == 0 for p, off in zip(primes, offsets))
    for Z in (m - H, m):
        assert row.a0 <= Z - H
        for endpoint in (Z, Z + H):
            # loglog X > 5, and even the first 1/108 harmonic lies on the plateau.
            assert 400*row.A*(endpoint - row.a0) > F(H**2, 108**2)
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
    assert not row.disk(j, m - F(1, 3))
    return row, m


def check_forms(m, primes):
    for subset in subsets(primes):
        r = prod(subset)
        a = gcd(m, r)
        b = r//a
        assert (m + 24) % b == 0 and gcd(a, b) == 1
        m0 = m % r
        c1, c2 = m0//a, (m0 + 24)//b
        assert m0 % a == (m0 + 24) % b == 0
        assert b*c2 - a*c1 == 24
        assert (b*c2 + a*c1)**2 - 4*a*b*c1*c2 == 24**2
        assert gcd(b, c1) == gcd(a, c2) == 1
        u = (m - m0)//r
        assert (b*u + c1, a*u + c2) == (m//a, (m + 24)//b)


def check_zero_and_projections(row, primes, phase):
    D = prod(primes)
    period = 108*D
    phase_marks = [j for j in range(108) if row.residue(j, 216) == phase]
    root_sets = {p: row.roots(p) for p in primes}
    projected = {}
    for kept in subsets(primes):
        r = prod(kept)
        lifts = phase_marks
        m = 108
        for p in kept:
            lifts = [crt(a, m, b, p) for a, b in product(lifts, root_sets[p])]
            m *= p
        assert m == 108*r and len(set(lifts)) == len(lifts)
        assert all(row.residue(j, 216) == phase
                   and row.residue(j, r)*(row.residue(j, r) + 24) % r == 0 for j in lifts)
        ell = D//r
        omitted = [p for p in primes if ell % p == 0]
        signed_lifts = (-1)**len(omitted)*prod(len(root_sets[p]) for p in omitted)
        projected[ell] = lifts, signed_lifts
    full = projected[1][0]
    for ell, (classes, signed_lifts) in projected.items():
        hits = Counter(j % (period//ell) for j in full)
        assert set(hits) == set(classes) and all(n == abs(signed_lifts) for n in hits.values())

    # These are the normalized mean coefficients of 2*F_i at either
    # literal endpoint, before multiplication by the common P_D(A).
    means = {ell: F(signed_lifts*len(classes), period)
             for ell, (classes, signed_lifts) in projected.items()}
    assert len(means) == 8 and sum(means.values()) == 0
    assert means[D] < 0 and sum(means.values()) - 2*means[D] != 0

    for k in (0, *(prod(part) for part in subsets(primes))):
        direct = Counter((k*j) % period for j in full) if gcd(k, D) == 1 else {}
        rebuilt = defaultdict(int)
        for ell, (classes, signed_lifts) in projected.items():
            if k % ell == 0:
                for j in classes:
                    rebuilt[(k*j) % period] += signed_lifts
        assert {a: b for a, b in rebuilt.items() if b} == direct


def main():
    assert 3**4 < V < F(5, 2)**7 and 96*4 > 3**5 and 96*7 < F(5, 2)**8
    for primes in MARK_SETS:
        assert set(primes) <= set(split_primes(V))
        row, _ = native(primes, 73, (0, 0, 0))
        check_bruns(row, primes)
        for phase in (73, 181):
            for offsets in product((0, 24), repeat=3):
                row, m = native(primes, phase, offsets)
                check_forms(m, primes)
                if offsets == (0, 0, 0):
                    check_zero_and_projections(row, primes, phase)
            print(f"{primes}, phase {phase}: eight true gate assignments, eight signed projections, both endpoint atoms")
    assert F(10, 9)*(4 + F(16, 3)) == F(280, 27)
    print("PASS: original rank-three bin coefficients, divided forms, exact projected means and physical cuts")


if __name__ == "__main__":
    main()
