#!/usr/bin/env python3
"""Exact finite controls for the marked 1/p gap-24 frequency family."""
from collections import Counter
from dataclasses import dataclass, replace
from fractions import Fraction as F
from math import gcd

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
    def a(self):
        return self.g**2*self.A + F(self.n**2, self.A) - 12

    def shift(self, k):
        return replace(self, c=self.c + k*self.s, b=self.b + k*self.t)

    def m(self, k):
        row = self.shift(k)
        return self.g**2*self.A + row.c**2 + row.b**2 - 12

    def disk(self, k, endpoint):
        return self.A*(self.x + k)**2 <= endpoint - self.a


def make_row(g, s, t):
    assert gcd(s, t) == 1 and s % 2 == 1 and t % 2 == 0
    c = (-(6//g)*pow(t, -1, abs(s))) % abs(s)
    if c % 2:
        c += s
    b, remainder = divmod(6//g + t*c, s)
    assert remainder == 0 and c % 2 == b % 2 == 0
    return Row(g, s, t, c, b)


def active_by_matrices(row, p):
    return {
        (c, b) for c in range(p) for b in range(p)
        if (row.s*b - row.t*c - row.n) % p == 0
        and (row.g**2*row.A + c*c + b*b - 12) % p in (0, (-24) % p)
    }


def root_count(row, p):
    A = row.A
    return 4 - 2*int(A % p == 0) - int((row.g*A - row.n) % p == 0) - int(
        (row.g*A + row.n) % p == 0
    )


def root_shifts(row, p):
    return [k for k in range(p) if row.m(k)*(row.m(k) + 24) % p == 0]


def marked_coordinates(row, p, epsilon, lift):
    """Evaluate the inverse lift and smooth correction as rational arguments."""
    if abs(row.s) >= abs(row.t):
        chart, signed_q, u = "s", row.s, row.t
        pivot_bottom, rhs, constant = lift.c, row.s*(lift.b % p) - row.n, -row.n
    else:
        chart, signed_q, u = "t", row.t, row.s
        pivot_bottom, rhs, constant = lift.b, row.n + row.t*(lift.c % p), row.n
    q = abs(signed_q)
    orientation = 1 if signed_q > 0 else -1
    smooth = F(-epsilon*constant*u, p*signed_q*row.A)
    if q % p == 0:
        modulus = p*q
        coefficient = epsilon*orientation*rhs
        correction = 0
    else:
        modulus = q
        coefficient = epsilon*orientation*constant*pow(p, -1, q)
        correction = F(epsilon*orientation*(pivot_bottom % p)*pow(q, -1, p), p)
    assert gcd(coefficient, modulus) == gcd(row.n, q)
    phase = F(coefficient*pow(u, -1, modulus), modulus) + correction + smooth
    assert (F(epsilon, p)*lift.x - phase).denominator == 1
    assert lift.s*lift.b - lift.t*lift.c == row.n
    return chart, q, u, pivot_bottom % (p*q)


def gate_histogram(row, phase, p, divisor):
    return Counter(k % p for k in range(108*divisor)
                   if row.m(k) % 216 == phase
                   and row.m(k)*(row.m(k) + 24) % divisor == 0)


def cyclotomic_five(histogram):
    """Coefficients in 1, z, z^2, z^3 for a primitive fifth root z."""
    return tuple(histogram[j] - histogram[4] for j in range(4))


def check_gates_and_lifts(row, p, optional):
    roots = root_shifts(row, p)
    pairs = {(row.shift(k).c % p, row.shift(k).b % p) for k in roots}
    assert pairs == active_by_matrices(row, p)
    assert len(pairs) == root_count(row, p) >= 2
    if p == 5:
        hist = Counter(roots)
        assert cyclotomic_five(hist) != cyclotomic_five(Counter({0: len(roots)}))

    for epsilon in (-1, 1):
        checks = [
            marked_coordinates(row, p, epsilon, row.shift(k if k % 2 == 0 else k + p))
            for k in roots
        ]
        chart, q, u, _ = checks[0]
        shifted = row.shift(2)
        shifted_angles = {(F(epsilon, p)*(shifted.x + k)) % 1
                          for k in root_shifts(shifted, p)}
        original_angles = {(F(epsilon, p)*(row.x + k)) % 1 for k in roots}
        assert shifted_angles == original_angles
        if q % p == 0:
            digits = {digit for _, _, _, digit in checks}
            assert len(digits) == len(roots)
            # Reduction to the original pivot loses all the active distinctions.
            assert len({digit % q for digit in digits}) == 1
            assert len({digit % p for digit in digits}) == 1

    counts = []
    for phase in PHASES:
        base = gate_histogram(row, phase, p, 1).total()
        assert base > 0
        hist = gate_histogram(row, phase, p, p)
        assert hist == Counter({k: base for k in roots})
        contracted = gate_histogram(row, phase, p, p*optional)
        assert contracted == Counter({k: n*root_count(row, optional) for k, n in hist.items()})
        counts.append(hist.total())
    return chart, q, u, len(roots), tuple(counts)


def check_real_starts(row):
    for phase in PHASES:
        k = next(k for k in range(540)
                 if row.m(k) % 216 == phase and row.m(k)*(row.m(k) + 24) % 5 == 0)
        atom = row.m(k)
        cube = 1
        while cube**3 < atom:
            cube += 1
        X, H = cube**3, cube**2
        assert F(X, 3) <= atom - H <= atom <= X
        assert row.disk(k, atom) and not row.disk(k, atom - F(1, 3))
        assert row.disk(k, atom + F(1, 3))
        assert int(row.disk(k, atom + H)) - int(row.disk(k, atom)) == 0
        assert int(row.disk(k, atom)) - int(row.disk(k, atom - H)) == 1
        assert int(row.disk(k, atom + H - F(1, 3))) - int(row.disk(k, atom - F(1, 3))) == 1


def main():
    test_rows = (
        make_row(1, 435, 2),
        make_row(1, 867, 650),
        make_row(1, 3, 650),
        make_row(1, 435, 866),
        make_row(3, -1, -2),
        make_row(1, -435, -2),
    )
    for row in test_rows:
        chart, q, u, roots, counts = check_gates_and_lifts(row, 5, 13)
        check_gates_and_lifts(row, 13, 5)
        print(f"g={row.g} (s,t)=({row.s},{row.t}) {chart}-pivot: "
              f"q={q}, u={u}, p=5 marked roots {roots}, phase gate counts {counts}")
    native = test_rows[0]
    shifts = root_shifts(native, 5)
    digits = sorted(native.shift(k).c % (5*native.s) for k in shifts)
    assert shifts == [0, 3, 4] and digits == [432, 1737, 2172]
    assert {digit % native.s for digit in digits} == {432}
    print("native q=435: marked lifts 432, 1737, 2172 mod 2175 all reduce to 432 mod 435")
    check_real_starts(test_rows[0])
    print("PASS: exact optional CRT, both signed lifts, and the extra active digit at 5 | q")
    print("PASS: original real starts, upper and lower endpoint equality in both phases")


if __name__ == "__main__":
    main()
