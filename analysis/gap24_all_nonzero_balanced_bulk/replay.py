#!/usr/bin/env python3
"""Exact lowest-harmonic, multi-period and tiny-top conductor controls."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from math import ceil, floor, gcd, isqrt, prod

P, Q = 13, 17
D, V = P*Q, P**2
X, H, SCALE = V**96, V**64, V**32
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


def choose_local(p, offset, shared):
    for s in range(p):
        if (s == 0) != shared:
            continue
        t = s - 3
        A = s*s + t*t
        for j in range(p):
            norm = A + (2 + s*j)**2 + (2 + t*j)**2 - 12
            if (norm + offset) % p == 0:
                return s, j
    raise AssertionError("no native local mark")


def native_row(phase, target_j, shared):
    offset_p, offset_q = (0, 24) if phase == 73 else (24, 0)
    s_p, j_p = choose_local(P, offset_p, shared % P == 0)
    s_q, j_q = choose_local(Q, offset_q, shared % Q == 0)
    zr_p = (s_p - 11)*pow(216, -1, P) % P
    zr_q = (s_q - 11)*pow(216, -1, Q) % Q
    z_class = crt_pair(zr_p, P, zr_q, Q)
    base = 46 if phase == 73 else -8
    j_class = crt_pair(base % 108, 108, crt_pair(j_p, P, j_q, Q), D)
    j = j_class + 108*D*ceil(F(target_j - j_class, 108*D))
    s_target = isqrt(X//(4*(1 + j*j)))
    z = (s_target - 11)//216
    z -= (z - z_class) % D
    row = Row(11 + 216*z, 8 + 216*z, 2, 2)
    assert gcd(row.s, D) == shared
    m = row.m(j)
    assert m % 216 == phase and (m + offset_p) % P == (m + offset_q) % Q == 0
    return row, j


def check_inverse(row, j, r):
    pivot, other = row.s, row.t
    z, companion = 2 + j*pivot, 2 + j*other
    shared = gcd(r, pivot)
    unshared = r//shared
    modulus = shared*pivot
    mark = z % unshared
    inv = pow(unshared, -1, modulus)*(
        (pivot*(companion % shared) - 6)*pow(other, -1, modulus) - mark
    )
    assert ((z - mark)//unshared - inv) % modulus == 0


def check_first_projection(row, j, phase, r, g_lo, R0):
    M = 108*r
    omitted = D//r
    mu = -1 if omitted in (P, Q) else 1
    assert 16*g_lo**2*row.A*R0/H**2 > F(1, M*M)
    for sign in (-1, 1):
        numerator = sign*108*D*F(1, M)
        assert numerator.denominator == 1 and gcd(numerator.numerator, D) == omitted
        signs = [weight for ell, weight in PROJECTIONS if numerator.numerator % ell == 0]
        assert sum(signs) == (omitted == 1)
    lifts = [j + M*k for k in range(omitted)]
    assert all(row.m(t) % 216 == phase and row.gate(t, r) for t in lifts)
    hits = sum(row.gate(t, D) for t in lifts)
    local = prod(F(sum(row.gate(t, p) for t in range(p)), p)
                 for p in (P, Q) if omitted % p == 0)
    assert F(mu*hits, 108*D) == F(mu, M)*local
    check_inverse(row, j, r)


def check_crossing(phase, r, g_lo, g_hi):
    M = 108*r
    shared = r
    target = ceil(F(3, 4)*SCALE*g_hi*M)
    row, j = native_row(phase, target, shared)
    atom = row.m(j)
    Z = atom - F(H, 2)
    R0, R1 = Z - row.a0, Z + H - row.a0
    assert F(X, 3) < Z < X and R0 >= H and 2*row.A < Z + 12
    assert not row.disk(j, Z) and row.disk(j, Z + H)
    assert int(row.disk(j, atom)) - int(row.disk(j, atom - H)) == 1
    assert int(row.disk(j, atom + H)) - int(row.disk(j, atom)) == 0

    lo0, hi0 = sqrt_bounds(R0/row.A)
    lo1, hi1 = sqrt_bounds(R1/row.A)
    advance_min = H/(row.A*(hi1 + hi0))
    assert advance_min > 3*M
    t_lo = floor((lo0 - row.x - j)/M + F(1, 2))
    t_hi = floor((hi0 - row.x - j)/M + F(1, 2))
    assert t_lo == t_hi and t_lo != 0
    nearest = j + M*t_lo
    assert abs(row.x + nearest - lo0) < M/2 and abs(row.x + nearest - hi0) < M/2
    assert abs(row.m(nearest) - Z) < 4*H
    check_first_projection(row, nearest, phase, r, g_lo, R0)


def check_far_and_conductor(phase, g_lo):
    period = 108*D
    shared = P if phase == 73 else Q
    row, j = native_row(phase, ceil(F(SCALE*period, 2*g_lo)), shared)
    F0 = row.x + j + F(period, 3)
    Z = row.a0 + row.A*F0**2
    R0 = Z - row.a0
    assert F(X, 3) < Z < X and R0 > H and 2*row.A < Z + 12
    assert (3*H)**2 < row.A*R0*period**2  # Delta < period/6.
    assert abs(row.m(j) - Z) > 4*H
    assert period/3 > 1 and F0 > 100*period
    check_first_projection(row, j, phase, D, g_lo, R0)

    other = D//shared
    for v in range(1, shared):
        base = j + 108*other*v
        bad = base + period*floor((F0 - row.x - base)/period + F(1, 2))
        if row.gate(bad, shared):
            continue
        assert abs(row.x + bad - F0) <= period/2
        assert row.m(bad) % 216 == phase and row.gate(bad, other)
        assert row.gate(j, D) and not row.gate(bad, D)
        pivot_shift = row.s*(bad - j)
        assert pivot_shift % row.s == 0 and pivot_shift % (shared*row.s) != 0
        return
    raise AssertionError("dropping the shared top-pivot digit should allow a false nearest mark")


def plateau_difference(indices, start, length, disk_sign):
    end = start + disk_sign*length
    return tuple(sum(F(QUARTERS[end*k % 4][i] - QUARTERS[start*k % 4][i], k) for k in indices)
                 for i in (0, 1))


def check_periods():
    # Quarter turns in units of a projected period, computed exactly
    # by the endpoints of the integrated exponential. Clipping uses
    # the same nonzero integer set for every swept period.
    for sign in (-1, 1):
        ks = [sign*k for k in range(1, 20)]
        for disk_sign in (-1, 1):
            assert plateau_difference(ks, 3, 28, disk_sign) == (0, 0)
            assert plateau_difference(ks, 3, 29, disk_sign) == plateau_difference(ks, 3, 1, disk_sign)
    print("whole-period control: seven complete periods cancel exactly on both signed clipped lattices")


def main():
    log_lo, log_hi = log_bounds(X)
    g_lo, g_hi = log_bounds(log_lo)[0], log_bounds(log_hi)[1]
    check_periods()
    for phase in (73, 181):
        for r in (1, P, Q, D):
            check_crossing(phase, r, g_lo, g_hi)
        check_far_and_conductor(phase, g_lo)
        print(f"phase {phase}: first harmonics at every projected period, native crossings and far shared-pivot false mark")
    print("PASS: true tiny top, repeated periods, projected signs, nearest marks and both endpoint atoms")


if __name__ == "__main__":
    main()
