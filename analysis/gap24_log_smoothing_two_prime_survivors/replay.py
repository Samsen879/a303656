#!/usr/bin/env python3
"""Integer and rational controls for the two-prime survivor at B=H/loglog X."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import floor, gcd, isqrt

P, Q = 13, 17
D = P * Q
V = P**2
X = V**96
H = V**64
SCALE = V**32


@dataclass(frozen=True)
class Row:
    s: int
    t: int
    c: int = 2
    b: int = 2
    g: int = 1

    def __post_init__(self):
        assert self.g in (1, 3)
        assert self.s % 2 == 1 and self.t % 2 == self.c % 2 == self.b % 2 == 0
        assert gcd(self.s, self.t) == 1 and self.s * self.b - self.t * self.c == self.n

    @property
    def n(self):
        return 6 // self.g

    @property
    def A(self):
        return self.s**2 + self.t**2

    @property
    def x(self):
        return F(self.s * self.c + self.t * self.b, self.A)

    @property
    def a0(self):
        return self.g**2 * self.A + F(self.n**2, self.A) - 12

    def bottom(self, j):
        return self.c + j * self.s, self.b + j * self.t

    def m(self, j):
        c, b = self.bottom(j)
        return self.g**2 * self.A + c**2 + b**2 - 12

    def gate(self, j, modulus):
        m = self.m(j)
        return m * (m + 24) % modulus == 0

    def disk(self, j, endpoint):
        return self.A * (self.x + j)**2 <= endpoint - self.a0


def crt_pair(a, p, b, q):
    return a + p * ((b - a) * pow(p, -1, q) % q)


def affine_row(z):
    return Row(11 + 216*z, 8 + 216*z)


def place_row(residue, target):
    z = (target - 11)//216
    return affine_row(z - (z - residue) % D)


def check_every_assignment():
    for phase, j in ((73, 46), (181, -8)):
        for p_offset, q_offset in product((0, 24), repeat=2):
            roots = [[z for z in range(prime) if (affine_row(z).m(j) + offset) % prime == 0]
                     for prime, offset in ((P, p_offset), (Q, q_offset))]
            assert all(roots)
            a = (1 if p_offset else P) * (1 if q_offset else Q)
            b = D//a
            mark = crt_pair(roots[0][0], P, roots[1][0], Q)
            row = place_row(mark, isqrt(X//(4*(1 + j*j))))
            m = row.m(j)
            assert m % 216 == phase and row.gate(j, D)
            assert m % a == (m + 24) % b == 0 and gcd(a, b) == 1
            m0 = m % D
            u = (m - m0)//D
            c1, c2 = m0//a, (m0 + 24)//b
            assert m0 % a == (m0 + 24) % b == 0
            assert gcd(b, c1) == gcd(a, c2) == 1
            assert b*c2 - a*c1 == 24
            assert (b*c2 + a*c1)**2 - 4*a*b*c1*c2 == 24**2
            assert (b*u + c1, a*u + c2) == (m//a, (m + 24)//b)
            for prime in (2, 3, 5, P, Q, 19):
                count = sum((b*z + c1)*(a*z + c2) % prime == 0 for z in range(prime))
                assert count == (1 if 24*D % prime == 0 else 2)
            check_endpoints_and_signs(row, j)
            print(f"phase {phase}: a={a}, b={b}; true CRT path, resultant 24 and literal endpoints")


def check_endpoints_and_signs(row, j):
    m = row.m(j)
    assert F(X, 3) <= m - H < m <= X
    assert m == row.a0 + row.A*(row.x + j)**2
    c, b = row.bottom(j)
    assert (row.s - b)**2 + (row.t + c)**2 == m
    assert (row.s + b)**2 + (row.t - c)**2 == m + 24
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
    assert not row.disk(j, m - F(1, 3))

    # Bounds using 5/2 < e < 3 give 5 < log log X < 8.
    assert 3**4 < V < F(5, 2)**6 and 96*4 > 3**5 and 96*6 < F(5, 2)**8
    lo, hi = F(5*SCALE, 256), F(8*SCALE, 256)
    clock = -(-9*SCALE//256)
    for sign in (-1, 1):
        xi = sign*(clock + F(1, 108*D))
        assert hi < abs(xi) < 2*lo and gcd(int(108*D*xi), D) == 1
    for start in (m - H, m, m - F(1, 3)):
        assert row.a0 <= start - H
        for endpoint in (start, start + H):
            assert 400*F(row.A, H**2)*(endpoint - row.a0) > (2*hi)**2

    # Merging the d=D and d=5D terms keeps rho(D)=+1, rho(5D)=-1.
    lifts = [j + 108*D*u for u in range(5)]
    assert all(row.gate(k, D) and row.m(k) % 216 == m % 216 for k in lifts)
    count = sum(row.gate(k, 5) for k in lifts)
    assert count == sum(row.gate(k, 5) for k in range(5))
    assert 0 <= count <= 4
    signed = F(1, 108*D) - F(2, 3)*F(count, 540*D)
    assert signed == F(1, 108*D)*(1 - F(2*count, 15)) > 0


def count_interval_class(left, right, residue, modulus):
    return (right - residue)//modulus - (left - 1 - residue)//modulus


def check_pivot(row):
    s_chart = abs(row.s) > abs(row.t)
    pivot, other = (row.s, row.t) if s_chart else (row.t, row.s)
    modulus = abs(pivot)
    determinant = row.n if s_chart else -row.n
    z0 = row.c if s_chart else row.b
    shared = gcd(D, modulus)
    unshared = D//shared
    conductor = shared*modulus
    left, right = -((9*modulus)//2), (17*modulus)//3
    actual = []
    for z in range(left, right + 1):
        if (z - z0) % modulus == 0 and row.gate((z - z0)//pivot, D):
            actual.append(z)

    roots = {prime: [j for j in range(prime) if row.gate(j, prime)] for prime in (P, Q)}
    selected = [j for j in range(D) if row.gate(j, D)]
    assert 0 < len(selected) == len(roots[P])*len(roots[Q]) <= 16
    assert set(selected) == {crt_pair(j, P, k, Q) for j, k in product(roots[P], roots[Q])}
    predicted = []
    count = 0
    for j in selected:
        c, b = row.bottom(j)
        z, companion = (c, b) if s_chart else (b, c)
        mark = z % unshared
        digit = companion % shared
        inv_other = pow(other, -1, conductor)
        inv_unshared = pow(unshared, -1, conductor)
        residue = inv_unshared*((pivot*digit - determinant)*inv_other - mark) % conductor
        assert ((z - mark)//unshared) % conductor == residue
        assert gcd(inv_unshared*(pivot*digit - determinant), conductor) <= row.n
        lo = -(-(left - mark)//unshared)
        hi = (right - mark)//unshared
        count += count_interval_class(lo, hi, residue, conductor)
        first = lo + (residue - lo) % conductor
        predicted.extend(mark + unshared*k for k in range(first, hi + 1, conductor))
    assert actual == sorted(predicted) and len(actual) == count

    phase_classes = {phase: next(j for j in range(108) if row.m(j) % 216 == phase)
                     for phase in (73, 181)}
    for prime in (P, Q):
        if shared % prime:
            continue
        # Keep the other prime and the physical phase while changing
        # the extra shared-pivot digit and losing the full mark.
        step = 108*(D//prime)
        i = 0 if s_chart else 1
        for phase, base in phase_classes.items():
            hit = crt_pair(base, 108, selected[0], D)
            miss = next(hit + step*k for k in range(prime) if not row.gate(hit + step*k, prime))
            dz = row.bottom(hit)[i] - row.bottom(miss)[i]
            assert row.m(hit) % 216 == row.m(miss) % 216 == phase
            assert row.gate(hit, D) and row.gate(miss, D//prime) and not row.gate(miss, D)
            assert dz % modulus == 0 and dz % conductor != 0
    return s_chart, shared


def check_far_controls():
    rows = (
        Row(11, 8), Row(13, 2, 10, 2), Row(17, 2, 14, 2), Row(221, 2, 218, 2),
        Row(11, 20, 14, 26), Row(11, 26, 4, 10), Row(11, 34, 16, 50), Row(11, 442, 8, 322),
        Row(13, 2, 12, 2, g=3),
    )
    assert {check_pivot(row) for row in rows} == set(product((False, True), (1, P, Q, D)))
    print("far completion: both pivot charts, both phases, all four overlap strata, exact signed intervals and extra-digit loss")

    root = crt_pair(next(z for z in range(P) if (z*z + 1) % P == 0), P,
                    next(z for z in range(Q) if (z*z + 1) % Q == 0), Q)
    z_class = (root - 19)*pow(432, -1, D) % D
    row = place_row(z_class, isqrt(X)//2)
    start = row.a0 + F(row.A, 4)
    assert F(X, 3) <= start < X and row.a0 <= start - H
    mark = crt_pair(0, 108, -root % D, D)
    period = 108*D
    center = F(1, 2) - row.x
    nearest = mark + period*floor((center - mark)/period + F(1, 2))
    assert abs(nearest - center) <= F(period, 2)
    assert row.m(nearest) % 216 == 181 and row.gate(nearest, D)
    assert (nearest**2 + 1) % D == 0 and nearest**2 >= D - 1
    assert row.m(nearest) - start > F(X*D, 16)
    miss = next(nearest + 108*Q*k for k in range(P) if not row.gate(nearest + 108*Q*k, P))
    assert row.m(miss) % 216 == 181 and row.gate(miss, Q) and not row.gate(miss, D)
    print("far obstruction: genuine full mark beyond XD/16 and same-phase one-prime false positive")


if __name__ == "__main__":
    assert H**3 == X**2 and SCALE**3 == X
    check_every_assignment()
    check_far_controls()
    print("PASS: eight native divisibility paths, two-prime harmonic signs and exact far controls")
