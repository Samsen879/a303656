#!/usr/bin/env python3
"""Exact collective marked incidence on a native complete semiprime block."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

X = 2**1152
H = 2**768
N = 2**186
P = 64
PHASES = (73, 181)
PRIMES = tuple(p for p in range(P+1, 2*P+1, 4)
               if all(p % q for q in range(2, isqrt(p)+1)))
PAIRS = tuple(combinations(PRIMES, 2))


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    def __post_init__(self):
        assert self.s % 2 == 1 and self.t % 2 == 0 and gcd(self.s, self.t) == 1
        assert 2*(self.s-self.t) == 6

    @property
    def A(self):
        return self.s**2+self.t**2

    @property
    def x(self):
        return F(2*(self.s+self.t), self.A)

    @property
    def a0(self):
        return self.A+F(36, self.A)-12

    def m(self, j):
        return self.A+(2+j*self.s)**2+(2+j*self.t)**2-12

    def disk(self, j, Y):
        return self.A*(self.x+j)**2 <= Y-self.a0


def crt(a, q, b, p):
    return a+q*((b-a)*pow(q, -1, p) % p)


def native_row():
    residue, modulus = 0, 1
    for p in PRIMES:
        i = next(i for i in range(1, p) if (i*i+1) % p == 0)
        residue = crt(residue, modulus, (i-19)*pow(432, -1, p) % p, p)
        modulus *= p
    M = (isqrt(X)//2-11)//216
    M -= (M-residue) % modulus
    row = Row(11+216*M, 8+216*M)
    assert row.m(0) % 216 == 181 and row.m(0) % prod(PRIMES) == 0
    return row


def root_shifts(row, p):
    return [j for j in range(p) if row.m(j)*(row.m(j)+24) % p == 0]


def base_shifts(row, phase):
    return [j for j in range(108) if row.m(j) % 216 == phase]


def nearest(residue, period, center):
    below = residue + period*((center-residue)//period)
    return min((below, below+period), key=lambda j: (abs(j-center), j))


def actual_pooled_marks(row, phase, center, roots):
    pooled = defaultdict(F)
    for p, q in PAIRS:
        D = p*q
        marks = {crt(crt(j, 108, u, p), 108*p, w, q)
                 for j in base_shifts(row, phase) for u in roots[p] for w in roots[q]}
        assert marks
        for ell in (1, p, q, D):
            r0 = D//ell
            period = 108*r0
            for a in marks:
                j = nearest(a % period, period, center)
                m = row.m(j)
                assert m > 0 and m % 216 == phase and m*(m+24) % r0 == 0
                assert abs(j-center) <= 54*r0 <= 216*P*P
                pooled[j] += F(1, ell)
    return pooled


def expected_mass(row, j, center, root_counts):
    """Independent three-way survivor formula at one actual shift."""
    paired = row.m(j)*(row.m(j)+24)
    live = [p for p in PRIMES if paired % p == 0]
    n = len(live)

    of_two = sum(nearest(j % (108*p*q), 108*p*q, center) == j
                 for p, q in combinations(live, 2))
    of_one = sum(
        sum(F(root_counts[q], q) for q in PRIMES if q != p)
        for p in live if nearest(j % (108*p), 108*p, center) == j
    )
    of_zero = sum(F(root_counts[p]*root_counts[q], p*q) for p, q in PAIRS) if (
        nearest(j % 108, 108, center) == j
    ) else F(0)
    mass = of_two+of_one+of_zero
    reciprocal_sum = sum(F(1, p) for p in PRIMES)
    assert mass <= n*(n-1)//2 + 4*n*reciprocal_sum + 8*reciprocal_sum**2
    return mass


def literal_turning(row):
    total_radius = F(3, 2**192)
    gap = F(H, row.A)/total_radius
    F0, F1 = (total_radius-gap)/2, (total_radius+gap)/2
    Z = row.a0+row.A*F0**2
    assert F(X, 3) <= Z <= X and Z-H < row.a0 < Z
    assert row.a0+row.A*F1**2 == Z+H and 0 < N*(F1-F0) < F(1, 64)
    assert F(row.A, H) >= F(N, 2)**2  # Entire band flat even at B=H.
    assert N < N+F(1, prod(PAIRS[0])) < 2*N
    assert (N+F(1, prod(PAIRS[0])))*F1 < F(1, 4)
    return F1


def check_pooled(row, F1):
    roots = {p: root_shifts(row, p) for p in PRIMES}
    counts = {p: len(shifts) for p, shifts in roots.items()}
    assert all(0 < count <= 4 for count in counts.values())
    for phase in PHASES:
        for sign in (-1, 1):
            center = -row.x+sign*F1
            actual = actual_pooled_marks(row, phase, center, roots)
            assert all(value == expected_mass(row, j, center, counts)
                       for j, value in actual.items())
            if phase == 181:
                # Every semiprime survives at the same literal shift, not as independent marks.
                shared = sum((1+F(counts[p], p))*(1+F(counts[q], q)) for p, q in PAIRS)
                assert actual[0] == shared >= len(PAIRS)
    print(f"complete block: {len(PRIMES)} split primes, all {len(PAIRS)} semiprimes")
    print("native j=0 in phase 181 is shared by every semiprime; exact three-way mass passed")


def check_signed_optional_and_atoms(row):
    p, q = PAIRS[0]
    D = p*q
    f = 17
    for phase in PHASES:
        j = crt(crt(base_shifts(row, phase)[0], 108, root_shifts(row, p)[0], p),
                108*p, root_shifts(row, q)[0], q)
        count = sum(row.m(j+108*D*u)*(row.m(j+108*D*u)+24) % f == 0 for u in range(f))
        assert count == len(root_shifts(row, f))
        # Original degree-two and degree-three Brun signs are +1 and -1.
        assert F(1, 108*D)-F(6, 11)*F(count, 108*D*f) == (
            (1-F(6*count, 11*f))/(108*D)
        )

        small = Row(11, 8)
        base = base_shifts(small, phase)[0]
        mark = crt(crt(base, 108, root_shifts(small, p)[0], p),
                   108*p, root_shifts(small, q)[0], q)
        center = isqrt(X//(2*small.A))
        shift = center-(center-mark) % (108*D)
        atom = small.m(shift)
        assert atom % 216 == phase and atom*(atom+24) % D == 0
        assert F(X, 3) <= atom-H <= atom <= X
        assert int(small.disk(shift, atom))-int(small.disk(shift, atom-H)) == 1
        assert int(small.disk(shift, atom+H))-int(small.disk(shift, atom)) == 0
        assert not small.disk(shift, atom-F(1, 3))


def main():
    assert X == P**192 and H**3 == X**2 and N*P == 2**192
    row = native_row()
    F1 = literal_turning(row)
    check_pooled(row, F1)
    check_signed_optional_and_atoms(row)
    print("PASS: exact real turning plateau, both phase gates, signed optional lifts and endpoint atoms")


if __name__ == "__main__":
    main()
