#!/usr/bin/env python3
"""Exact finite controls for the fixed gap-24 integer-mode proof."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, prod

PHASES = (73, 181)
MODES = (1, -1, 2, -2)


@dataclass(frozen=True)
class Row:
    g: int
    s: int
    t: int
    c: int
    b: int

    @property
    def n(self):
        return 6 // self.g

    @property
    def A(self):
        return self.s**2 + self.t**2

    @property
    def x0(self):
        return F(self.s*self.c + self.t*self.b, self.A)

    @property
    def a(self):
        return self.g**2*self.A + F(self.n**2, self.A) - 12

    def m(self, k):
        return self.g**2*self.A + (self.c + k*self.s)**2 + (self.b + k*self.t)**2 - 12

    def disk(self, k, endpoint):
        return self.A*(self.x0 + k)**2 <= endpoint - self.a


def make_row(g, s, t):
    assert g in (1, 3) and gcd(s, t) == 1
    assert s % 2 == 1 and t % 2 == 0
    n = 6 // g
    c = (-n*pow(t, -1, abs(s))) % abs(s)
    if c % 2:
        c += s
    b, remainder = divmod(n + t*c, s)
    assert remainder == 0 and b % 2 == c % 2 == 0
    return Row(g, s, t, c, b)


def pivot(row, xi):
    s, t = row.s, row.t
    if abs(s) >= abs(t):
        chart = "s+" if s > 0 else "s-"
        return chart, abs(s), t, -xi*row.n*(1 if s > 0 else -1), F(
            xi*row.n*t, s*row.A
        )
    chart = "t+" if t > 0 else "t-"
    return chart, abs(t), s, xi*row.n*(1 if t > 0 else -1), F(
        -xi*row.n*s, t*row.A
    )


def base_counts_from_matrix(row):
    """Independent definition by determinant matrices modulo 216."""
    counts = dict.fromkeys(PHASES, 0)
    total = 0
    for c in range(216):
        for b in range(216):
            if (row.s*b - row.t*c - row.n) % 216 == 0:
                total += 1
                m = (row.g**2*row.A + c*c + b*b - 12) % 216
                if m in counts:
                    counts[m] += 1
    assert total == 216
    return counts


def root_formula(row, p):
    A = row.A
    return 4 - 2*int(A % p == 0) - int((row.g*A - row.n) % p == 0) - int(
        (row.g*A + row.n) % p == 0
    )


def check_row(row):
    for k in (-3, 0, 2, 9):
        m = row.m(k)
        assert m == row.a + row.A*(row.x0 + k)**2
        assert m % 4 == (2 if k % 2 else 1)
        # The same atom is included at a right endpoint and excluded at a left endpoint.
        assert not row.disk(k, m - F(1, 3))
        assert row.disk(k, m)
        assert row.disk(k, m + F(1, 3))
        assert int(row.disk(k, m)) - int(row.disk(k, m - 1)) == 1
        assert int(row.disk(k, m + 1)) - int(row.disk(k, m)) == 0

    charts = set()
    for xi in MODES:
        chart, q, u, N, correction = pivot(row, xi)
        assert 0 < abs(N) <= 12
        assert abs(correction) <= F(abs(N), q*q)
        if q > 1:
            modular_lift = F(N * pow(u, -1, q), q)
            assert (xi*row.x0 - modular_lift - correction).denominator == 1
        charts.add(chart)
    assert len(charts) == 1
    return charts.pop()


def gate_size(row, alpha, d):
    return sum(row.m(k) % 216 == alpha and row.m(k)*(row.m(k) + 24) % d == 0
               for k in range(108*d))


def check_native_phases():
    for row, alpha in ((make_row(1, 3, 2), 73), (make_row(1, 11, 8), 181)):
        modular_counts = base_counts_from_matrix(row)
        assert modular_counts[alpha] == 2*gate_size(row, alpha, 1) > 0
        gate_counts = []
        for d, primes in ((1, ()), (5, (5,)), (13, (13,)), (65, (5, 13))):
            for p in primes:
                roots = sum(row.m(k)*(row.m(k) + 24) % p == 0 for k in range(p))
                assert roots == root_formula(row, p)
            gate = gate_size(row, alpha, d)
            assert gate == gate_size(row, alpha, 1)*prod(root_formula(row, p) for p in primes)
            gate_counts.append(gate)
        signed_contraction = 1 - F(2, 15)*root_formula(row, 5)
        assert signed_contraction == {73: F(7, 15), 181: F(11, 15)}[alpha]
        print(f"phase {alpha}: exact base count {modular_counts[alpha]}/216, "
              f"joint gates {tuple(gate_counts)}, d=1,5 contraction {signed_contraction}")
    ordinary = make_row(1, 1, 0)
    opposite = make_row(1, 3, 10)
    assert root_formula(ordinary, 5) == root_formula(opposite, 5) == 3
    assert root_formula(make_row(3, 1, 2), 5) == 2


def cyclotomic_reduce(exponents):
    """Represent a sum of powers of a primitive 40th root exactly."""
    coefficients = [0]*40
    for exponent in exponents:
        coefficients[exponent % 40] += 1
    # Phi_40(x) = x^16 - x^12 + x^8 - x^4 + 1.
    for degree in range(39, 15, -1):
        top = coefficients[degree]
        coefficients[degree] = 0
        for shift, sign in ((4, 1), (8, -1), (12, 1), (16, -1)):
            coefficients[degree - shift] += sign*top
    return tuple(coefficients[:16])


def check_completion():
    q = 8
    interval = range(-5, 0)
    units = tuple(u for u in range(q) if gcd(u, q) == 1)
    # The frequency twist is u/5, so it is off the pivot's Fourier grid.
    for N in (2, -2, 12, -12):
        direct_exponents = [
            5*N*pow(u, -1, q) + 8*u for u in interval if gcd(u, q) == 1
        ]
        complete_exponents = [
            5*(N*pow(v, -1, q) + j*(v-u)) + 8*u
            for j in range(q) for v in units for u in interval
        ]
        assert cyclotomic_reduce(direct_exponents*q) == cyclotomic_reduce(complete_exponents)
        assert cyclotomic_reduce(direct_exponents) != cyclotomic_reduce(
            [-e for e in direct_exponents]
        )


def main():
    charts = {
        check_row(make_row(g, s, t))
        for g in (1, 3)
        for s, t in ((9, 4), (-9, 4), (5, 12), (5, -12), (1, 0))
    }
    assert charts == {"s+", "s-", "t+", "t-"}
    check_native_phases()
    check_completion()
    print("PASS: four signed pivot charts, both gcd strata, integral endpoint atoms")
    print("PASS: exact complex completion at a non-grid twist with composite pivot")


if __name__ == "__main__":
    main()
