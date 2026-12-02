#!/usr/bin/env python3
"""Exact unequal-scale support, signed lift and shared-pivot checks."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from math import ceil, floor, gcd, isqrt, prod

P, Q = 5, 257
D = P*Q
X, H, SCALE = Q**108, Q**72, Q**36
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


def support(row, endpoint, r, g_lo, g_hi):
    R = endpoint - row.a0
    xi = F(1, 108*r)
    low = sqrt_bounds(row.A*g_lo/H)[0] + g_lo*sqrt_bounds(row.A*R)[0]/H
    high = sqrt_bounds(row.A*g_hi/H)[1] + g_hi*sqrt_bounds(row.A*R)[1]/H
    if xi < 4*low:
        return "plateau"
    if 4*high < xi < 20*low:
        return "outer"
    assert xi > 20*high
    return "inactive"


def check_signed_lifts(row, j, phase):
    for ell, mu in PROJECTIONS:
        r = D//ell
        period = 108*r
        for sign in (-1, 1):
            k = sign*F(108*D, period)
            assert k.denominator == 1 and gcd(k.numerator, D) == ell
            terms = [w for divisor, w in PROJECTIONS if k.numerator % divisor == 0]
            assert sum(terms) == (ell == 1)
        actual = [j + period*u for u in range(ell)]
        assert all(row.m(i) % 216 == phase and row.gate(i, r) for i in actual)
        hits = sum(row.gate(i, D) for i in actual)
        removed_mass = prod(F(sum(row.gate(i, p) for i in range(p)), p)
                            for p in (P, Q) if ell % p == 0)
        assert hits > 0 and F(mu*hits, 108*D) == F(mu, period)*removed_mass

    # Both D and D*13 are on the original Brun support: they contain
    # two and three marked prime factors and all are <=v.
    optional = 13
    root_count = sum(row.gate(i, optional) for i in range(optional))
    actual_lifts = sum(row.gate(j + 108*D*u, D*optional) for u in range(optional))
    y = F(optional + 1, 2*optional - 1)
    signed = F(1, 108*D) - y*F(actual_lifts, 108*D*optional)
    assert actual_lifts == root_count and signed == F(1, 108*D)*(1 - y*F(root_count, optional)) > 0


def check_marked_conductor(row, j, F0, phase, shared):
    for r in (1, P, Q, D):
        pivot, other = row.s, row.t
        z, companion = 2 + j*pivot, 2 + j*other
        d = gcd(pivot, r)
        e = r//d
        modulus = d*pivot
        mark = z % e
        correction = (pivot*(companion % d) - 6)*pow(other, -1, modulus)
        res = pow(e, -1, modulus)*(correction - mark)
        assert ((z - mark)//e - res) % modulus == 0
    period = 108*D
    for p in (P, Q):
        if shared % p:
            continue
        q = D//p
        for digit in range(1, p):
            base = j + 108*q*digit
            bad = base + period*floor((F0 - row.x - base)/period + F(1, 2))
            if row.gate(bad, p):
                continue
            assert abs(row.x + bad - F0) <= period/2
            assert row.m(bad) % 216 == phase and row.gate(bad, q)
            assert not row.gate(bad, D)
            dz = row.s*(bad - j)
            assert dz % row.s == 0 and dz % (p*row.s) != 0
            break
        else:
            raise AssertionError("coarse conductor should admit a false mark")


def check_asymmetric_native(phase, shared, g_lo, g_hi):
    period = 108*D
    target = ceil(F(SCALE*period, 2*g_lo))
    row, j = native_row(phase, target, shared)
    F0 = row.x + j + F(period, 3)
    Z = row.a0 + row.A*F0**2
    R0 = Z - row.a0
    assert F(X, 3) < Z < X and R0 > H and 2*row.A < Z + 12
    assert (3*H)**2 < row.A*R0*period**2 and row.gate(j, D)
    assert row.m(j) % 216 == phase
    for endpoint in (Z, Z + H):
        statuses = [support(row, endpoint, r, g_lo, g_hi) for r in (1, P, Q, D)]
        assert statuses == ["inactive", "outer", "plateau", "plateau"]
    atom = row.m(j)
    assert int(row.disk(j, atom)) - int(row.disk(j, atom - H)) == 1
    assert int(row.disk(j, atom + H)) - int(row.disk(j, atom)) == 0
    check_signed_lifts(row, j, phase)
    check_marked_conductor(row, j, F0, phase, shared)


def check_full_removal_at_other_row(phase, g_lo, g_hi):
    target = ceil(F(108*SCALE, 2*g_lo))
    row, j = native_row(phase, target, 1)
    start = row.m(j) - F(H, 2)
    assert F(X, 3) < start < X and row.a0 <= start - H
    assert row.gate(j, D) and row.m(j) % 216 == phase
    assert support(row, start, 1, g_lo, g_hi) == "plateau"
    assert support(row, start + H, 1, g_lo, g_hi) == "plateau"
    check_signed_lifts(row, j, phase)


def check_disjoint_mass():
    def primes(lo, hi):
        return [p for p in range(lo, min(hi, Q + 1))
                if p % 4 == 1 and all(p % d for d in range(2, isqrt(p) + 1))]

    blocks = ((primes(4, 8), primes(64, 128)),
              (primes(8, 16), primes(64, 128)),
              (primes(4, 8), primes(256, 512)))
    denominators = [p*q for ps, qs in blocks for p in ps for q in qs]
    assert len(denominators) == len(set(denominators)) and D in denominators
    assert all(d**80 < X for d in denominators)
    mass = sum(F(1, d) for d in denominators)
    assert mass == sum(sum(F(1, p) for p in ps)*sum(F(1, q) for q in qs) for ps, qs in blocks)
    assert sum(denominators) <= max(denominators)**2
    print("dyadic cover: exact reciprocal masses add once over three disjoint unequal-scale blocks")


def main():
    check_disjoint_mass()
    assert D > Q and D**80 < X and F(1, 108) < F(1, 87)
    assert 4 <= P < 8 and 256 <= Q < 512 and Q > 50*P
    log_lo, log_hi = log_bounds(X)
    g_lo, g_hi = log_bounds(log_lo)[0], log_bounds(log_hi)[1]
    for phase in (73, 181):
        for shared in (1, P, Q, D):
            check_asymmetric_native(phase, shared, g_lo, g_hi)
        check_full_removal_at_other_row(phase, g_lo, g_hi)
        print(f"phase {phase}: four unequal pivot strata and signed lifts; first supports differ by survivor")
    print("PASS: 5/257 split-prime block, distinct profile supports, false coarse marks and both atoms")


if __name__ == "__main__":
    main()
