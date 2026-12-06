#!/usr/bin/env python3
"""Exact controls for the first lower band and the paired endpoint lemma."""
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


def check_harmonics(row, j, phase, n_min, n_max):
    for omitted, mu in PROJECTIONS:
        r = D//omitted
        period = 108*r
        for sign in (-1, 1):
            xi = sign*(ceil(5*n_max/4) + F(1, period))
            assert n_max < abs(xi) < 2*n_min
            k = 108*D*xi
            assert k.denominator == 1 and gcd(k.numerator, D) == omitted
            terms = [(a, b) for a, b in PROJECTIONS if k.numerator % a == 0]
            assert (omitted, mu) in terms
            assert sum(b for _, b in terms) == (omitted == 1)
        lifts = [j + period*u for u in range(omitted)]
        assert all(row.gate(k, r) and row.m(k) % 216 == phase for k in lifts)
        hits = sum(row.gate(k, D) for k in lifts)
        local_mass = prod(F(sum(row.gate(u, p) for u in range(p)), p)
                          for p in (P, Q) if omitted % p == 0)
        assert F(mu*hits, 108*D) == F(mu, period)*local_mass and hits > 0

    # The original signed d=D and d=5D subtotal at the genuine full mark.
    optional = sum(row.gate(j + 108*D*u, 5) for u in range(5))
    assert 0 <= optional <= 4
    assert F(1, 108*D) - F(2, 3)*F(optional, 540*D) > 0
    return ceil(5*n_max/4) + F(1, 108*D)


def check_endpoints(row, j, xi, n_max, g_min, adverse):
    m = row.m(j)
    assert F(X, 3) < m - H < m < X
    assert int(row.disk(j, m)) - int(row.disk(j, m - H)) == 1
    assert int(row.disk(j, m + H)) - int(row.disk(j, m)) == 0
    start = m - F(1, 3)
    assert row.a0 <= start - H and not row.disk(j, start) and row.disk(j, start + H)

    for z in (start, m - H, m):
        radii = []
        for end in (z, z + H):
            R = end - row.a0
            assert 16*g_min**2*row.A*R/H**2 > (2*n_max)**2
            radii.append(sqrt_bounds(R/row.A))
        denom_lo = sum(lo for lo, _ in radii)
        denom_hi = sum(hi for _, hi in radii)
        phase_lo = xi*H/(row.A*denom_hi)
        phase_hi = xi*H/(row.A*denom_lo)
        if adverse:
            # The magnitude of the plateau chord is at least sqrt(2).
            assert F(1, 4) < phase_lo < phase_hi < F(3, 8)
        else:
            assert 0 < phase_lo < phase_hi < F(1, 256)


def check_geometric_bills():
    # Exact finite check with representative scales. Each interval may
    # have a clipped last bin, and the quadratic displacement stays summable.
    widths = [F(1, 2**19)]
    while widths[-1] < F(1, 17):
        widths.append(min(2*widths[-1], F(1, 17)))
    group_scales = [2**j for j in range(18)]
    for nh in (3, 32, 701):
        attenuation = [min(F(1), F(nh, s)) for s in group_scales]
        linear = sum(s*f*len(widths) for s, f in zip(group_scales, attenuation))
        quadratic = sum(widths)*sum(attenuation)
        assert linear <= nh*len(widths)*len(group_scales)
        assert quadratic <= 3*widths[-1]*sum(attenuation)
    print("dyadic near ledger: linear count and quadratic displacement summed separately")


def main():
    assert H**3 == X**2 and SCALE**3 == X
    log_lo, log_hi = log_bounds(X)
    g_lo, g_hi = log_bounds(log_lo)[0], log_bounds(log_hi)[1]
    L_lo, L_hi = 1 + log_lo, 1 + log_hi
    n_lo = SCALE*g_lo/(512*L_hi)
    n_hi = SCALE*g_hi/(512*L_lo)
    target = ceil(128*L_hi/g_lo)
    for phase, base in ((73, 46), (181, 100)):
        for adverse in (False, True):
            j = base + 108*ceil(F(target - base, 108)) if adverse else base
            for offsets in product((0, 24), repeat=2):
                row = native_row(j, offsets)
                assert row.m(j) % 216 == phase
                assert all((row.m(j) + offset) % p == 0 for p, offset in zip((P, Q), offsets))
                xi = check_harmonics(row, j, phase, n_lo, n_hi)
                check_endpoints(row, j, xi, n_hi, g_lo, adverse)
            result = "chord bounded away from zero" if adverse else "phase below 1/256 turn"
            print(f"phase {phase}, j={j}: {result}; four prime assignments and both cuts")
    check_geometric_bills()
    print("PASS: matched plateau, native adverse chord, signed projections and both atoms")


if __name__ == "__main__":
    main()
