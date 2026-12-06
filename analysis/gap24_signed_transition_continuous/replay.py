#!/usr/bin/env python3
"""Exact transition joins, native branch changes and summed frequency costs."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, gcd, isqrt, prod

P, Q = 13, 17
D, V = P*Q, P**2
X, H, SCALE = V**96, V**64, V**32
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

    def __post_init__(self):
        assert (self.s % 216, self.t % 216) == (11, 8)
        assert gcd(self.s, self.t) == 1 and 2*(self.s - self.t) == 6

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

    def disk(self, j, y):
        return self.A*(self.x + j)**2 <= y - self.a0


def native_row(j, offsets):
    def roots(p, offset):
        a, b = 1 + j*j, 8*j  # Coefficients of 2*(m(j)+offset).
        c = 9*a - 8 + 2*offset
        disc = -(3*j*j + (-1 if offset == 0 else 7))**2
        assert b*b - 4*a*c == 4*disc
        return [z for z in range(p)
                if (a*(19 + 432*z)**2 + b*(19 + 432*z) + c) % p == 0]

    p_roots, q_roots = (roots(p, offset) for p, offset in zip((P, Q), offsets))
    assert p_roots and q_roots
    first, second = p_roots[0], q_roots[0]
    residue = first + P*((second - first)*pow(P, -1, Q) % Q)
    z = (isqrt(X)//(2*j) - 11)//216
    z -= (z - residue) % D
    return Row(11 + 216*z, 8 + 216*z)


def dyadic_pieces(a, b):
    while a < b:
        u = min(2*a, b)
        yield a, u
        a = u


def magnitudes(period, section):
    left, right = section
    return range(ceil(period*left), ceil(period*right))


def check_geometric_join():
    for r in (1, P, Q, D):
        period = 108*r
        a, b = F(7, period), F(19, period)
        pieces = list(dyadic_pieces(a, b))
        assert pieces == [(a, 2*a), (2*a, b)]
        first, last = (list(magnitudes(period, cut)) for cut in pieces)
        assert first == list(range(7, 14)) and last == list(range(14, 19))
        for sign in (-1, 1):
            original = [sign*k for k in (*first, *last) if gcd(k, r) == 1]
            direct = [sign*k for k in magnitudes(period, (a, b)) if gcd(k, r) == 1]
            assert original == direct
            assert sign*14 in original and sign*19 not in original
        assert list(magnitudes(period, (a, b - F(1, 3*period)))) == first + last

    for a, b in ((F(7, 11), F(215, 43)), (F(1), F(2**41) + F(1, 3))):
        pieces = list(dyadic_pieces(a, b))
        left_scales = [n for n, _ in pieces]
        assert pieces[-1][1] == b and len(pieces) > 1
        assert sum(1/n for n in left_scales) < 2/a
        assert sum(1/n**2 for n in left_scales) < F(4, 3)/a**2
        # The clipped last band's majorant uses its left edge.
        lower, upper = pieces[-1]
        assert 1/lower > 1/upper
    print("frequency joins: left-inclusive lattice boundaries and geometric 1/N and 1/N^2 ledgers")


def check_threshold_groups():
    for n in (F(9, 7), F(18, 7), F(36, 7)):
        H0, B0 = 256, 32
        scales = [2**j for j in range(8, 15) if B0*n/2 <= 2**j]
        factors = [min(F(1), n*H0/s) for s in scales]
        linear = sum(s*f for s, f in zip(scales, factors))
        assert linear <= len(scales)*n*H0
        saturated = sum(s <= n*H0 for s in scales)
        assert sum(factors) < saturated + 2
    print("near groups: threshold recomputed at each left scale, with a geometric attenuation tail")


def transition_parameters():
    log_lo, log_hi = log_bounds(X)
    L_lo, L_hi = 1 + log_lo, 1 + log_hi
    g_lo, g_hi = log_bounds(log_lo)[0], log_bounds(log_hi)[1]
    root_lo = sqrt_bounds(log_bounds(L_lo)[0])[0]
    root_hi = sqrt_bounds(log_bounds(L_hi)[1])[1]
    T_lo = SCALE*g_lo/(256*L_hi)
    T_hi = SCALE*g_hi/(256*L_lo)
    upper_lo, upper_hi = T_lo*root_lo, T_hi*root_hi
    assert 2*T_hi < upper_lo < upper_hi < 4*T_lo
    mark_target = ceil(F(256, 3)*L_hi/g_lo)
    return T_lo, T_hi, upper_lo, g_lo, mark_target


def check_moving_branch(row, j, phase, T_lo, T_hi, upper_lo, g_lo):
    m = row.m(j)
    assert F(X, 3) < m - H < m < X and m % 216 == phase
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
    position = row.x + j
    for start in (m - H, m - F(1, 3), m):
        assert row.a0 <= start - H
        # The same active row is paired using the first left scale T
        # and estimated separately using the second left scale 2T.
        S_squared = row.A*(start - row.a0)
        assert (H*T_hi)**2 < S_squared < (2*H*T_lo)**2
        for endpoint in (start, start + H):
            R = endpoint - row.a0
            assert 16*g_lo**2*row.A*R/H**2 > (4*T_hi)**2
            width = F(1, 16)
            assert (position - width)**2 < R/row.A < (position + width)**2

    for omitted, mu in PROJECTIONS:
        r = D//omitted
        period = 108*r
        shifts = [j + period*u for u in range(omitted)]
        assert all(row.m(k) % 216 == phase and row.gate(k, r) for k in shifts)
        hits = sum(row.gate(k, D) for k in shifts)
        local_lift = prod(F(sum(row.gate(v, p) for v in range(p)), p)
                          for p in (P, Q) if omitted % p == 0)
        assert hits > 0 and F(mu*hits, 108*D) == F(mu, period)*local_lift

        left = ceil(5*T_hi/4) + F(1, period)
        right = ceil((2*T_hi + upper_lo)/2) + F(1, period)
        assert T_hi < left < 2*T_lo <= 2*T_hi < right < upper_lo
        for sign, magnitude in product((-1, 1), (left, right)):
            k = 108*D*sign*magnitude
            assert k.denominator == 1 and gcd(k.numerator, D) == omitted
            terms = [(d, w) for d, w in PROJECTIONS if k.numerator % d == 0]
            assert (omitted, mu) in terms
            assert sum(w for _, w in terms) == (omitted == 1)


def main():
    assert H**3 == X**2 and SCALE**3 == X
    check_geometric_join()
    check_threshold_groups()
    T_lo, T_hi, upper_lo, g_lo, target = transition_parameters()
    for phase, base in ((73, 46), (181, 100)):
        j = base + 108*ceil(F(target - base, 108))
        for offsets in product((0, 24), repeat=2):
            row = native_row(j, offsets)
            assert all((row.m(j) + offset) % p == 0 for p, offset in zip((P, Q), offsets))
            check_moving_branch(row, j, phase, T_lo, T_hi, upper_lo, g_lo)
        print(f"phase {phase}, j={j}: same native row on both bands; pairing threshold changes at 2T")
    print("PASS: true transition, all signed projected periods, all prime assignments and both atoms")


if __name__ == "__main__":
    main()
