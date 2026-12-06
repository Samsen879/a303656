#!/usr/bin/env python3
"""Exact norm-branch and low-band controls."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from itertools import product
from math import ceil, floor, gcd, isqrt, prod

P, Q = 13, 17
D, V = P*Q, P**2
POWER = 12288
X, H, SCALE = V**POWER, V**(2*POWER//3), V**(POWER//3)
PROJECTIONS = ((1, 1), (P, -1), (Q, -1), (D, 1))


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


def small_norm_row(phase, offsets, target):
    base = 46 if phase == 73 else -8
    j = base + 108*ceil(F(target - base, 108))
    roots = []
    for prime, offset in zip((P, Q), offsets):
        a = 1 + j*j
        b = 8*j
        c = 9*a - 8 + 2*offset
        roots.append(next(z for z in range(prime)
                          if (a*(19 + 432*z)**2 + b*(19 + 432*z) + c) % prime == 0))
    residue = crt_pair(roots[0], P, roots[1], Q)
    z = (isqrt(X)//(2*j) - 11)//216
    z -= (z - residue) % D
    return Row(11 + 216*z, 8 + 216*z, 2, 2), j


def large_norm_row(phase, offsets):
    # With b=2c+6, the top (M c+1,M b+2) has determinant six.
    M = crt_pair(3, 216, 0, D) + 216*D
    phase_c = 40 if phase == 73 else 14
    p_c = 7 if offsets[0] == 0 else 6
    q_c = 7 if offsets[1] == 0 else 3
    c_class = crt_pair(phase_c, 216, crt_pair(p_c, P, q_c, Q), D)
    c = isqrt(X//10)//M
    c -= (c - c_class) % (216*D)
    b = 2*c + 6
    return Row(M*c + 1, M*b + 2, c, b), 0


def check_inverse_mark(row, j, r):
    if abs(row.s) > abs(row.t):
        pivot, other, n = row.s, row.t, 6
        z, companion = row.bottom(j)
    else:
        pivot, other, n = row.t, row.s, -6
        companion, z = row.bottom(j)
    Q0 = abs(pivot)
    shared = gcd(r, Q0)
    unshared = r//shared
    modulus = shared*Q0
    z_star = z % unshared
    t0 = companion % shared
    inverse_class = pow(unshared, -1, modulus)*(
        (pivot*t0 - n)*pow(other, -1, modulus) - z_star
    )
    assert ((z - z_star)//unshared - inverse_class) % modulus == 0


def check_projections(row, j, phase, n_lo, n_hi):
    for omitted, mu in PROJECTIONS:
        r = D//omitted
        period = 108*r
        check_inverse_mark(row, j, r)
        lifts = [j + period*a for a in range(omitted)]
        assert all(row.residue(k, 216) == phase and row.gate(k, r) for k in lifts)
        hits = sum(row.gate(k, D) for k in lifts)
        density = prod(F(sum(row.gate(a, p) for a in range(p)), p)
                       for p in (P, Q) if omitted % p == 0)
        assert F(mu*hits, 108*D) == F(mu, period)*density and hits > 0
        for sign in (-1, 1):
            xi = sign*(ceil(5*n_hi/4) + F(1, period))
            assert n_hi < abs(xi) < 2*n_lo
            k = xi*(108*D)
            assert k.denominator == 1 and gcd(k.numerator, D) == omitted


def check_branch(row, j, large, g_lo, n_hi):
    m = row.m(j)
    assert F(X, 3) < m - H < m < X
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
    z = m - F(1, 3)
    assert row.a0 <= z - H and not row.disk(j, z) and row.disk(j, z + H)
    S2 = row.A*(z - row.a0)
    gamma = z + 12
    assert S2 == row.A*(gamma - row.A) - 36
    assert (2*row.A > gamma) == large
    width = F(1, 32)
    if large:
        assert 0 < gamma - row.A < 5*S2/X
        # At this width the quadratic term genuinely exceeds Sw;
        # the small-radius determinant box is the right bound.
        assert (row.A*width)**2 > 100*S2
    else:
        assert S2/X < row.A < 4*S2/X
        assert (row.A*width)**2 < S2
    for endpoint in (z, z + H):
        R = endpoint - row.a0
        assert 16*g_lo**2*row.A*R/H**2 > (2*n_hi)**2
        if large:
            assert R/row.A < width**2
            assert R/row.A < 20*S2/X**2
        else:
            assert R/row.A > 10**6
            assert R/row.A < 2*X**2/S2


def main():
    assert H**3 == X**2 and SCALE**3 == X
    v_lo, v_hi = log_bounds(V)
    log_lo, log_hi = POWER*v_lo, POWER*v_hi
    g_lo, g_hi = log_bounds(log_lo)[0], log_bounds(log_hi)[1]
    L_lo, L_hi = log_lo + 1, log_hi + 1
    h_lo, h_hi = log_bounds(L_lo)[0], log_bounds(L_hi)[1]
    j_lo = floor(sqrt_bounds(L_lo)[0]/(1 + h_hi))
    j_hi = floor(sqrt_bounds(L_hi)[1]/(1 + h_lo))
    assert j_lo == j_hi
    scale = 2**j_lo
    assert scale > 2*L_hi
    n_lo, n_hi = SCALE*g_lo/(256*scale), SCALE*g_hi/(256*scale)
    target = ceil(64*scale/g_lo)
    print(f"exact cutoff fixture: J={j_lo}, factor={scale}, below N0/(2L)")
    for phase in (73, 181):
        for large in (False, True):
            for offsets in product((0, 24), repeat=2):
                row, j = (large_norm_row(phase, offsets) if large
                          else small_norm_row(phase, offsets, target))
                assert all((row.m(j) + o) % p == 0 for p, o in zip((P, Q), offsets))
                check_branch(row, j, large, g_lo, n_hi)
                check_projections(row, j, phase, n_lo, n_hi)
            shape = "large norm / small radius" if large else "small norm / large radius"
            print(f"phase {phase}: {shape}, four true prime assignments, all projected periods")
    print("PASS: genuine lower-band harmonics, two norm branches, exact cuts and CRT signs")


if __name__ == "__main__":
    main()
