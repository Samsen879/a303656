#!/usr/bin/env python3
"""Exact active-radius, frequencies, signed lifts, and dyadic ledgers."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, isqrt, prod

P, Q = 13, 17
D, V = P*Q, P**2
X, H, SCALE = V**96, V**64, V**32


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    def __post_init__(self):
        assert self.s % 216 == 11 and self.t % 216 == 8
        assert gcd(self.s, self.t) == 1 and self.s - self.t == 3

    @property
    def A(self):
        return self.s**2 + self.t**2

    @property
    def x(self):
        return F(2*(self.s + self.t), self.A)

    @property
    def a0(self):
        return self.A + F(36, self.A) - 12

    def m(self, j):
        return self.A + (2 + j*self.s)**2 + (2 + j*self.t)**2 - 12

    def gate(self, j, modulus):
        m = self.m(j)
        return m*(m + 24) % modulus == 0

    def disk(self, j, end):
        return self.A*(self.x + j)**2 <= end - self.a0


def crt_pair(a, p, b, q):
    return a + p*((b - a)*pow(p, -1, q) % q)


def row_for(K, phase, offsets):
    base = 46 if phase == 73 else -8
    j = base + 108*ceil(F(K - base, 108))
    quadratic, linear = 1 + j*j, 8*j  # Coefficients of 2*(m(j)+offset).
    solutions = []
    for prime, offset in zip((P, Q), offsets):
        constant = 9*quadratic - 8 + 2*offset
        discriminant = -(3*j*j + (-1 if offset == 0 else 7))**2
        assert linear**2 - 4*quadratic*constant == 4*discriminant
        roots = [z for z in range(prime)
                 if (quadratic*(19 + 432*z)**2 + linear*(19 + 432*z) + constant) % prime == 0]
        assert roots
        solutions.append(roots[0])
    root = crt_pair(solutions[0], P, solutions[1], Q)
    z = (isqrt(X)//(2*j) - 11)//216
    z -= (z - root) % D
    return Row(11 + 216*z, 8 + 216*z), j


def check_projection(row, j, phase, projected, K, N_lo, N_hi):
    omitted = D//projected
    mu = -1 if omitted in (P, Q) else 1
    period = 108*projected
    lifts = [j + period*k for k in range(omitted)]
    assert all(row.m(k) % 216 == phase and row.gate(k, projected) for k in lifts)
    hits = sum(row.gate(k, D) for k in lifts)
    missing = [prime for prime in (P, Q) if omitted % prime == 0]
    local_roots = {p: sum(row.gate(u, p) for u in range(p)) for p in missing}
    assert hits == prod(local_roots.values()) > 0
    assert F(mu*hits, 108*D) == F(mu, period)*prod(F(count, p) for p, count in local_roots.items())

    clock = ceil(F(9*SCALE, 256*K))
    for sign in (-1, 1):
        xi = sign*(clock + F(1, period))
        assert N_hi < abs(xi) < 2*N_lo
        numerator = 108*D*xi
        assert numerator.denominator == 1 and gcd(numerator.numerator, D) == omitted
        terms = [(d, weight) for d, weight in ((1, 1), (P, -1), (Q, -1), (D, 1))
                 if numerator.numerator % d == 0]
        assert (omitted, mu) in terms
        assert sum(weight for _, weight in terms) == (omitted == 1)


def check_row(K, phase, offsets):
    row, j = row_for(K, phase, offsets)
    m = row.m(j)
    assert all((m + offset) % p == 0 for p, offset in zip((P, Q), offsets))
    assert row.m(j) % 216 == phase and K <= j < K + 108
    assert m == row.a0 + row.A*(j + row.x)**2
    assert F(X, 3) < m - H < m < X
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0

    # The two endpoints are both close to the same actual mark, whose
    # absolute projection grows with K. Everything is tested by squaring.
    start, width = m - F(1, 3), F(1, 16)
    position = row.x + j
    assert row.a0 <= start - H and position - width > K//2
    N_lo = F(5*SCALE, 256*K)
    N_hi = F(8*SCALE, 256*K)
    for end in (start, start + H):
        radius_squared = (end - row.a0)/row.A
        assert (position - width)**2 < radius_squared < (position + width)**2
        assert 400*F(row.A, H**2)*(end - row.a0) > (2*N_hi)**2
    assert int(row.disk(j, start + H)) - int(row.disk(j, start)) == 1
    for projected in (1, P, Q, D):
        check_projection(row, j, phase, projected, K, N_lo, N_hi)


def clipped_doubles(start, stop):
    widths = [start]
    while widths[-1] < stop:
        widths.append(min(2*widths[-1], stop))
    return widths


def check_ledgers():
    for last in (F(54), F(54*P), F(54*D), F(2**17, 3)):
        widths = clipped_doubles(F(1, 16), last)
        assert widths[-1] == last
        assert sum(1/w for w in widths) < 3/widths[0]
        for K in (1, 128, 256):
            assert sum((w + K)/w for w in widths) < len(widths) + 3*K/widths[0]
    for first in (F(7, 3), F(16), F(521, 11)):
        scales = clipped_doubles(first, first*53)
        # In a clipped terminal frequency band its weight is that of
        # the *left* boundary, never the final upper cutoff.
        assert sum(1/N for N in scales[:-1]) < 2/first
    print("geometric ledger: clipped distances, clipped frequency intervals and single radius cost")


if __name__ == "__main__":
    assert H**3 == X**2 and SCALE**3 == X
    # These strict inequalities with 5/2 < e < 3 give 5 < log log X < 8.
    assert 3**4 < V < F(5, 2)**6 and 96*4 > 3**5 and 96*6 < F(5, 2)**8
    for K in (128, 256):
        for phase in (73, 181):
            for offsets in product((0, 24), repeat=2):
                check_row(K, phase, offsets)
            print(f"N0/{K}, phase {phase}: four assignments, both endpoints, all signed projections")
    check_ledgers()
    print("PASS: original harmonic lifts, increasing active radius and signed atom convention")
