#!/usr/bin/env python3
"""Exact native controls for the squarefree gap-24 marked-character packet."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

DENOMINATOR = 65
PHASES = (73, 181)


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
    def x(self):
        return F(self.s*self.c + self.t*self.b, self.A)

    @property
    def a0(self):
        return self.g**2*self.A + F(self.n**2, self.A) - 12

    def bottom(self, k):
        return self.c + k*self.s, self.b + k*self.t

    def m(self, k):
        return self.g**2*self.A + self.c**2 + self.b**2 - 12 + (
            2*k*(self.s*self.c + self.t*self.b) + k*k*self.A
        )

    def disk(self, k, endpoint):
        return self.A*(self.x + k)**2 <= endpoint - self.a0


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


def bottom_roots(row, modulus):
    """Independent residue-matrix enumeration, including modulus one."""
    roots = set()
    for c in range(modulus):
        for b in range(modulus):
            if (row.s*b - row.t*c - row.n) % modulus:
                continue
            m = row.g**2*row.A + c*c + b*b - 12
            if m*(m + 24) % modulus == 0:
                roots.add((c, b))
    return roots


def root_count_prime(row, p):
    A = row.A
    return 4 - 2*int(A % p == 0) - int((row.g*A - row.n) % p == 0) - int(
        (row.g*A + row.n) % p == 0
    )


def pivot(row):
    if abs(row.s) >= abs(row.t):
        return "s", row.s, row.t
    return "t", row.t, row.s


def marked_argument(row, D, sign, c, b):
    chart, signed_q, u = pivot(row)
    q = abs(signed_q)
    orientation = 1 if signed_q > 0 else -1
    shared = gcd(q, D)
    coprime = D // shared
    Q = shared*q
    assert gcd(coprime, Q) == 1
    if chart == "s":
        z = c
        coefficient = row.s*(b % shared) - row.n
        smooth = F(sign*row.n*u, D*signed_q*row.A)
    else:
        z = b
        coefficient = row.n + row.t*(c % shared)
        smooth = F(-sign*row.n*u, D*signed_q*row.A)
    inverse_term = coefficient * pow(u, -1, Q)
    assert (z - inverse_term) % Q == 0
    assert gcd(coefficient, Q) == gcd(row.n, q)
    argument = F(sign*orientation*inverse_term*pow(coprime, -1, Q), Q) + smooth
    if coprime > 1:
        argument += F(sign*orientation*(z % coprime)*pow(Q, -1, coprime), coprime)
    return argument, z % Q


def check_native_row(row):
    D = DENOMINATOR
    chart, signed_q, _ = pivot(row)
    q = abs(signed_q)
    shared = gcd(D, q)
    coprime = D // shared
    active = bottom_roots(row, D)
    shifts = [k for k in range(D) if row.m(k)*(row.m(k) + 24) % D == 0]
    assert {(c % D, b % D) for c, b in map(row.bottom, shifts)} == active
    assert len(active) == root_count_prime(row, 5)*root_count_prime(row, 13)
    local_a = bottom_roots(row, shared)
    local_m = bottom_roots(row, coprime)
    projection = Counter(((c % shared, b % shared), (c % coprime, b % coprime))
                         for c, b in active)
    assert projection == Counter({(left, right): 1 for left in local_a for right in local_m})

    digits = set()
    for k in shifts:
        even_k = k if k % 2 == 0 else k + D
        c, b = row.bottom(even_k)
        assert c % 2 == b % 2 == 0 and row.s*b - row.t*c == row.n
        x_lift = F(row.s*c + row.t*b, row.A)
        for sign in (-1, 1):
            argument, digit = marked_argument(row, D, sign, c, b)
            assert (F(sign, D)*x_lift - argument).denominator == 1
            assert (F(sign, D)*(row.x + k) - argument).denominator == 1
            digits.add(digit)
    assert len(digits) == len(local_a)
    assert len({digit % q for digit in digits}) == 1
    if shared > 1:
        assert len(digits) > 1

    for phase in PHASES:
        base = gate_histogram(row, phase, 1).total()
        assert base > 0
        assert gate_histogram(row, phase, D) == Counter({k: base for k in shifts})

    print(f"{chart}-pivot {signed_q:5d}, g={row.g}, shared part {shared:2d}, "
          f"active marks {len(active):2d}, shared lift digits {len(digits):2d}")
    return chart, shared


def gate_histogram(row, phase, divisor):
    return Counter(k % DENOMINATOR for k in range(108*divisor)
                   if (m := row.m(k)) % 216 == phase and m*(m + 24) % divisor == 0)


def check_optional_and_harmonics(row):
    D = DENOMINATOR
    p = 17
    roots = root_count_prime(row, p)
    assert len(bottom_roots(row, p)) == roots
    for phase in PHASES:
        base = gate_histogram(row, phase, D)
        actual = gate_histogram(row, phase, D*p)
        assert actual == Counter({k: count*roots for k, count in base.items()})

        # Degrees two and three have Brun coefficients +1 and -1 for v >= 17.
        local_weight = F(p + 1, 2*p - 1)
        ratio = 1 - local_weight*F(roots, p)
        assert ratio == F(163, 187)
        for k in base:
            signed = F(base[k], 108*D) - local_weight*F(actual[k], 108*D*p)
            assert signed == ratio*F(base[k], 108*D)

    for d in (1, 5, 13, 17, D, 5*p, 13*p, D*p):
        for sign in (-1, 1):
            harmonic = F(108*d*sign, D)
            assert (harmonic.denominator == 1) == (d % D == 0)
            if d % D == 0:
                assert harmonic == 108*sign*(d//D)


def check_endpoints(row):
    D = DENOMINATOR
    for phase in PHASES:
        k = next(k for k in range(108*D)
                 if (m := row.m(k)) % 216 == phase and m*(m + 24) % D == 0)
        atom = row.m(k)
        cube = isqrt(isqrt(atom))
        while cube**3 < atom:
            cube += 1
        X, H = cube**3, cube**2
        assert F(X, 3) <= atom - H <= atom <= X
        assert atom == row.a0 + row.A*(row.x + k)**2
        assert row.disk(k, atom) and not row.disk(k, atom - F(1, 3))
        assert int(row.disk(k, atom)) - int(row.disk(k, atom - H)) == 1
        assert int(row.disk(k, atom + H)) - int(row.disk(k, atom)) == 0
        assert int(row.disk(k, atom + H - F(1, 3))) - int(row.disk(k, atom - F(1, 3))) == 1


def main():
    rows = [make_row(1, s, t) for s, t in (
        (3, 2), (435, 2), (2379, 2), (7995, 2),
        (3, 218), (3, 1730), (3, 3458), (3, 650),
        (-435, -2), (-3, -650),
    )]
    rows.append(make_row(3, -1, -2))
    checked = {check_native_row(row) for row in rows}
    assert checked == {(chart, a) for chart in ("s", "t") for a in (1, 5, 13, 65)}
    check_optional_and_harmonics(rows[1])
    check_endpoints(rows[1])
    print("PASS: D=65, both charts, all shared strata, both signed arguments and native phases")
    print("PASS: optional 17 signed factor 163/187, admissible harmonics, and literal endpoint atoms")


if __name__ == "__main__":
    main()
