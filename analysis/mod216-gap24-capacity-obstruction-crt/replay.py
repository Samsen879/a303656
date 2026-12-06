#!/usr/bin/env python3
"""Exact finite controls for the gap-24 capacity boundary."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, prod


SEEDS = {
    73: (3, 2, 654, 438),
    181: (11, 8, 2, 2),
}


@dataclass(frozen=True)
class Row:
    g: int
    s: int
    t: int
    c: int
    b: int

    def __post_init__(self):
        assert self.g in (1, 3) and gcd(self.s, self.t) == 1
        assert self.s % 2 and all(x % 2 == 0 for x in (self.t, self.c, self.b))
        assert self.s * self.b - self.t * self.c == self.n

    @property
    def n(self):
        return 6 // self.g

    @property
    def A(self):
        return self.s**2 + self.t**2

    @property
    def x0(self):
        return F(self.s * self.c + self.t * self.b, self.A)

    @property
    def a0(self):
        return self.g**2 * self.A + F(self.n**2, self.A) - 12

    def m(self, k):
        return self.g**2 * self.A + (self.c + k*self.s)**2 + (self.b + k*self.t)**2 - 12

    def actual_pair(self, k):
        c, b = self.c + k*self.s, self.b + k*self.t
        return (
            (self.g*self.s - b)**2 + (self.g*self.t + c)**2,
            (self.g*self.s + b)**2 + (self.g*self.t - c)**2,
        )

    def gate(self, alpha, d):
        return {k for k in range(108*d)
                if self.m(k) % 216 == alpha
                and self.m(k)*(self.m(k) + 24) % d == 0}


def lift(alpha, j):
    s0, t0, c0, b0 = SEEDS[alpha]
    s, t = s0 + 1080*j, t0 + 1080*j
    assert gcd(s, t) == 1
    correction, remainder = divmod(6 - s*b0 + t*c0, 1080)
    assert remainder == 0
    u = (pow(s, -1, t) * correction) % t
    w = (s*u - correction) // t
    return Row(1, s, t, c0 + 1080*w, b0 + 1080*u)


def cube_ceiling(value):
    low, high = 0, 1
    while high**3 < value:
        high *= 2
    while high - low > 1:
        middle = (high + low) // 2
        if middle**3 < value:
            low = middle
        else:
            high = middle
    return high


def guaranteed_cosine(x0):
    """Return (frequency, sign) where the cosine magnitude is at least 1/2."""
    residue = x0 % 1
    distance = min(residue, 1 - residue)
    if distance <= F(1, 6):
        return 1, 1
    if distance >= F(1, 3):
        return 1, -1
    return 2, -1


def expected_p_roots(row, p):
    if row.A % p == 0:
        return 2
    return 4 - int((row.g*row.A - row.n) % p == 0) - int(
        (row.g*row.A + row.n) % p == 0
    )


def count_p_roots(row, p):
    first = {k for k in range(p) if row.m(k) % p == 0}
    second = {k for k in range(p) if (row.m(k) + 24) % p == 0}
    assert first.isdisjoint(second)
    return len(first) + len(second)


def in_closed_disk(row, k, endpoint):
    return row.A*(row.x0 + k)**2 <= endpoint - row.a0


def check_native_row(alpha, j, report=False):
    row = lift(alpha, j)
    assert row.m(0) % 216 == alpha and row.m(0) % 5 == 1
    z = F(row.A * 10000, 9983)
    scale = cube_ceiling(z)
    upper = scale**3
    width = scale**2
    assert F(upper, 3) <= z <= upper
    assert z >= 12000 and width <= z / 1000
    assert all(F(706, 1000)**2*z <= coord**2 <= F(707, 1000)**2*z
               for coord in (row.s, row.t))
    lo2 = (z - row.a0) / row.A
    hi2 = (z + width - row.a0) / row.A
    assert 0 < lo2 < hi2 < F(1, 144)
    assert F(row.A, width) >= F(1, 4)  # Both plateaus contain 1 and 2 for B <= H.

    counts = {}
    gates = {}
    for d, primes in ((1, ()), (5, (5,)), (13, (13,)), (65, (5, 13))):
        gate = row.gate(alpha, d)
        other_alpha = 254 - alpha
        assert {(k + 54*d) % (108*d) for k in gate} == row.gate(other_alpha, d)
        assert gate
        if d in (1, 5):
            assert 0 in gate
        for k in gate:
            assert (row.m(k + 108*d) - row.m(k)) % (216*d) == 0
            assert row.actual_pair(k) == (row.m(k), row.m(k) + 24)
        counts[d] = len(gate)
        gates[d] = gate
        assert len(gate) == counts[1]*prod(expected_p_roots(row, p) for p in primes)
        assert all(count_p_roots(row, p) == expected_p_roots(row, p) for p in primes)

    # Exact coefficient histograms at shared rational frequencies.
    for denominator, active, optional, prime in ((108, 1, 5, 5),
                                                 (5, 5, 65, 13),
                                                 (540, 5, 65, 13)):
        assert active == denominator // gcd(denominator, 108)
        active_histogram = Counter(k % denominator for k in gates[active])
        optional_histogram = Counter(k % denominator for k in gates[optional])
        assert optional_histogram == {
            residue: count*expected_p_roots(row, prime)
            for residue, count in active_histogram.items()
        }
    # Dropping the mark at the active prime 5 would give a full histogram.
    assert len({k % 5 for k in gates[5]}) == expected_p_roots(row, 5) < 5

    frequency, sign = guaranteed_cosine(row.x0)
    divisor, coefficient = (5, -F(2, 3)) if sign > 0 else (1, F(1))
    assert sign * coefficient < 0
    factor = 2*abs(coefficient)*F(counts[divisor], 108*divisor)*F(1, 2)*6
    assert factor >= F(1, 135)
    # Signed contraction differs from the absolute-value treatment on actual gates.
    signed_factor = 1 - F(2, 3)*F(counts[5], counts[1]*5)
    assert signed_factor == {73: F(7, 15), 181: F(11, 15)}[alpha]
    assert signed_factor < 1 + F(2, 3)*F(counts[5], counts[1]*5)

    # The same integer atom is excluded at a lower cut and kept at an upper cut.
    atom = row.m(0)
    assert atom > width
    assert not in_closed_disk(row, 0, atom - F(1, 3))
    assert in_closed_disk(row, 0, atom)
    assert in_closed_disk(row, 0, atom + F(1, 3))
    assert int(in_closed_disk(row, 0, atom + width)) - int(in_closed_disk(row, 0, atom)) == 0
    assert int(in_closed_disk(row, 0, atom)) - int(in_closed_disk(row, 0, atom - width)) == 1

    if report:
        print(f"phase {alpha}: d=1,5,13,65 gate counts {tuple(counts.values())}, "
              f"signed factor {signed_factor}, adverse (d,xi)=({divisor},{frequency}), "
              f"certified row charge >= ({factor})*H/Z")


def main():
    assert (F(1001, 1000) - F(996872, 10**6) + F(1, 1000)) / F(996872, 10**6) < F(1, 144)
    for alpha, seed in SEEDS.items():
        row = Row(1, *seed)
        assert (row.m(0) % 216, row.m(0) % 5) == (alpha, 1)
        assert row.actual_pair(0) == (row.m(0), row.m(0) + 24)
        check_native_row(alpha, 4096, report=True)
        check_native_row(alpha, 4097)
    controls = (
        (Row(1, 1, 0, 0, 6), 3),  # gA = n mod 5
        (Row(1, 3, 10, 0, 2), 3),  # gA = -n mod 5
        (Row(3, 1, 2, 0, 2), 2),  # A = 0 mod 5
        (Row(3, 1, 4, 0, 2), 4),
    )
    for row, count in controls:
        assert count_p_roots(row, 5) == expected_p_roots(row, 5) == count
    turns = (F(0), F(1, 6), F(1, 4), F(1, 3), F(1, 2), F(5, 6))
    assert tuple(map(guaranteed_cosine, turns)) == (
        (1, 1), (1, 1), (2, -1), (1, -1), (1, -1), (1, 1)
    )
    print("PASS: native gates and opposite-phase toggle, exact endpoints, CRT frequency histograms, singular and nonsingular roots")
    print("Scope: independent adverse charges, not a sign or size claim for the signed sum or Boolean count.")


if __name__ == "__main__":
    main()
