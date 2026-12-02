#!/usr/bin/env python3
"""Exact signed finite-sum and native pooled-shell controls."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from math import ceil, floor, gcd, isqrt

P, Q = 13, 17
D, V = P*Q, P**2
POWER = 96
X, H = V**POWER, V**(2*POWER//3)
SCALE = V**(POWER//4)  # X/H times X^(-1/12).
PROJECTIONS = ((1, 1), (P, -1), (Q, -1), (D, 1))
QUARTERS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def log_unit_interval(x):
    """Bound log(x) for 1 <= x <= 2 using the positive atanh series."""
    assert 1 <= x <= 2
    t = (x - 1)/(x + 1)
    terms = 14
    lower = 2*sum(t**(2*j + 1)/(2*j + 1) for j in range(terms))
    upper = lower + 2*t**(2*terms + 1)/((2*terms + 1)*(1 - t*t))
    return lower, upper


def log_bounds(x):
    x = F(x)
    assert x >= 1
    exponent = 0
    while x > 2:
        x /= 2
        exponent += 1
    lo2, hi2 = log_unit_interval(F(2))
    lo, hi = log_unit_interval(x)
    # Round outward before taking another logarithm.
    denominator = 2**40
    lower = F(floor(denominator*(lo + exponent*lo2)), denominator)
    upper = F(ceil(denominator*(hi + exponent*hi2)), denominator)
    return lower, upper


def sqrt_bounds(x):
    denominator = 2**55
    root = isqrt(x.numerator*denominator**2//x.denominator)
    lo, hi = F(root, denominator), F(root + 1, denominator)
    assert lo**2 <= x < hi**2
    return lo, hi


@dataclass(frozen=True)
class Row:
    s: int
    t: int
    c: int
    b: int

    def __post_init__(self):
        assert self.s % 2 == 1 and self.t % 2 == self.c % 2 == self.b % 2 == 0
        assert gcd(self.s, self.t) == 1 and self.s*self.b - self.t*self.c == 6

    @cached_property
    def A(self):
        return self.s**2 + self.t**2

    @cached_property
    def x(self):
        return F(self.s*self.c + self.t*self.b, self.A)

    @cached_property
    def a0(self):
        return self.A + F(36, self.A) - 12

    def bottom(self, j):
        return self.c + j*self.s, self.b + j*self.t

    def m(self, j):
        c, b = self.bottom(j)
        return self.A + c*c + b*b - 12

    def residue(self, j, modulus):
        s, t = self.s % modulus, self.t % modulus
        c = (self.c + j*s) % modulus
        b = (self.b + j*t) % modulus
        return (s*s + t*t + c*c + b*b - 12) % modulus

    def gate(self, j, r):
        m = self.residue(j, r)
        return m*(m + 24) % r == 0

    def disk(self, j, y):
        return self.A*(self.x + j)**2 <= y - self.a0


def crt_pair(a, p, b, q):
    return a + p*((b - a)*pow(p, -1, q) % q)


def native_mark(phase, offset_p, offset_q, target_j, target_m):
    base = 46 if phase == 73 else -8
    j = base + 108*ceil(F(target_j - base, 108))
    roots = []
    for prime, offset in ((P, offset_p), (Q, offset_q)):
        a, b = 1 + j*j, 8*j
        c = 9*a - 8 + 2*offset
        roots.append(next(z for z in range(prime)
                          if (a*(19 + 432*z)**2 + b*(19 + 432*z) + c) % prime == 0))
    residue = crt_pair(roots[0], P, roots[1], Q)
    s_target = isqrt(floor(target_m/(2*(1 + j*j))))
    z = (s_target - 11)//216
    z -= (z - residue) % D
    return Row(11 + 216*z, 8 + 216*z, 2, 2), j


def check_native_row(row, j, phase, Z, g_lo, g_hi, N_lo, N_hi):
    m = row.m(j)
    assert 8*H < m - Z < 16*H and row.residue(j, 216) == phase
    assert row.a0 <= Z - H
    R0, R1 = Z - row.a0, Z + H - row.a0
    f0_lo, f0_hi = sqrt_bounds(R0/row.A)
    f1_lo, _ = sqrt_bounds(R1/row.A)
    projection = row.x + j
    # Avoid subtracting the two ultraclose numerical radii.
    d = m - Z
    delta_lo = d/(row.A*(projection + f0_hi))
    delta_hi = d/(row.A*(projection + f0_lo))
    diff_hi = H/(row.A*(f1_lo + f0_lo))
    assert 0 < 2*diff_hi < delta_lo < delta_hi < F(1, 32)
    assert (d/(4*delta_lo))**2 < row.A*R0
    assert (d/delta_hi)**2 > row.A*R0

    lower = sqrt_bounds(row.A*g_lo/H)[0] + g_lo*sqrt_bounds(row.A*R0)[0]/H
    upper = sqrt_bounds(row.A*g_hi/H)[1] + g_hi*sqrt_bounds(row.A*R0)[1]/H
    for omitted, mu in PROJECTIONS:
        period = 108*(D//omitted)
        flat = ceil(5*N_hi/4) + F(1, period)
        edge = ceil(5*upper) + F(1, period)
        assert N_hi < flat < 2*N_lo and flat < 4*lower
        assert 4*upper < edge < 6*lower
        for sign in (-1, 1):
            for magnitude in (flat, edge):
                k = sign*108*D*magnitude
                assert k.denominator == 1 and gcd(k.numerator, D) == omitted
                actual = [(d0, w) for d0, w in PROJECTIONS if k.numerator % d0 == 0]
                assert (omitted, mu) in actual
                assert sum(w for _, w in actual) == (omitted == 1)

    central = m - F(H, 2)
    assert row.a0 <= central - H
    assert not row.disk(j, central) and row.disk(j, central + H)
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
    return row.A*R0


def gaussian_sum(terms):
    return tuple(sum(vector[i]*weight for vector, weight in terms) for i in (0, 1))


def check_wide_signed_sum():
    # A toy plateau numerator interval, in exact fourth roots of unity.
    # Its endpoints are separated; clipping is exact on both lattices.
    modulus = 108*D
    lower, upper = F(3, 2*modulus), F(258, modulus)
    ks = range(ceil(modulus*lower), ceil(modulus*upper))
    assert ks.start == 2 and ks.stop == 258
    for sign in (-1, 1):
        signed = [sign*k for k in ks]
        for disk_sign in (-1, 1):
            start, end = (1, 3) if disk_sign > 0 else (3, 1)
            lower_sum = gaussian_sum([(QUARTERS[start*k % 4], F(1, k)) for k in signed])
            upper_sum = gaussian_sum([(QUARTERS[end*k % 4], F(1, k)) for k in signed])
            difference = tuple(a - b for a, b in zip(upper_sum, lower_sum))
            inverse_by_class = [sum(F(1, k) for k in signed if k % 4 == residue)
                                for residue in range(4)]
            regrouped = tuple(sum(
                (QUARTERS[(end*c) % 4][i] - QUARTERS[(start*c) % 4][i])*inverse_by_class[c]
                for c in range(4)
            ) for i in (0, 1))
            assert regrouped == difference and difference[0] == 0
            separated_mass = sum(F(2, abs(k)) for k in signed if k % 2)
            assert separated_mass > 4*abs(difference[1]) > 0
    print("exact clipped plateau: both signed numerator and disk directions, cancellation across the full interval")


def main():
    check_wide_signed_sum()
    log_lo, log_hi = log_bounds(X)
    g_lo, g_hi = log_bounds(log_lo)[0], log_bounds(log_hi)[1]
    N_lo, N_hi = SCALE*g_lo/256, SCALE*g_hi/256
    assert V**8 > 2*(1 + log_hi)
    Z = F(X, 2) + F(1, 3)
    assert F(X, 3) <= Z < X
    for phase, p_offset, q_offset in ((73, 0, 24), (181, 24, 0)):
        scales = []
        for target_j in (512, V**8):
            row, j = native_mark(phase, p_offset, q_offset, target_j, Z + 12*H)
            assert (row.m(j) + p_offset) % P == (row.m(j) + q_offset) % Q == 0
            scales.append(check_native_row(row, j, phase, Z, g_lo, g_hi, N_lo, N_hi))
        assert scales[0] > 16**2*scales[1]
        print(f"phase {phase}: two separated S-groups, one physical [8H,16H] shell, genuine power-cutoff harmonics")
    print("PASS: pooled near shell, crossing and both atoms, all signed projected periods")


if __name__ == "__main__":
    main()
