#!/usr/bin/env python3
"""Exact controls for reduced varying numerators in the gap-24 packet."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

D = 65
PHASES = (73, 181)


@dataclass(frozen=True)
class Row:
    s: int
    t: int
    c: int
    b: int

    @property
    def A(self):
        return self.s**2 + self.t**2

    @property
    def x(self):
        return F(self.s*self.c + self.t*self.b, self.A)

    @property
    def a0(self):
        return self.A + F(36, self.A) - 12

    def bottom(self, j):
        return self.c + j*self.s, self.b + j*self.t

    def m(self, j):
        c, b = self.bottom(j)
        return self.A + c*c + b*b - 12

    def disk(self, j, endpoint):
        return self.A*(self.x + j)**2 <= endpoint - self.a0


def make_row(s, t):
    assert gcd(s, t) == 1 and s % 2 == 1 and t % 2 == 0
    c = (-6*pow(t, -1, abs(s))) % abs(s)
    if c % 2:
        c += s
    b, remainder = divmod(6 + t*c, s)
    assert remainder == 0 and c % 2 == b % 2 == 0
    return Row(s, t, c, b)


def marked_argument(row, k, c, b):
    if abs(row.s) >= abs(row.t):
        chart, signed_q, u, z = "s", row.s, row.t, c
        smooth = F(6*k*u, D*signed_q*row.A)
    else:
        chart, signed_q, u, z = "t", row.t, row.s, b
        smooth = F(-6*k*u, D*signed_q*row.A)
    q = abs(signed_q)
    a = gcd(D, q)
    coprime = D // a
    Q = a*q
    assert a == 5 and coprime == 13 and gcd(Q, coprime) == 1
    assert gcd(k, D) == 1
    lift = row.s*(b % a) - 6 if chart == "s" else 6 + row.t*(c % a)
    orientation = 1 if signed_q > 0 else -1
    N = k*orientation*pow(coprime, -1, Q)*lift
    assert gcd(N, Q) == gcd(6*k, q)
    inv = pow(u, -1, Q)
    assert (z - lift*inv) % Q == 0
    split = F(N*inv, Q) + F(k*orientation*pow(Q, -1, coprime)*(z % coprime), coprime)
    return chart, q, Q, gcd(N, Q), split + smooth


def gate_histogram(row, phase, divisor):
    return Counter(j % D for j in range(108*divisor)
                   if (m := row.m(j)) % 216 == phase and m*(m + 24) % divisor == 0)


def check_lifts_and_gates(row):
    root_shifts = [j for j in range(D) if row.m(j)*(row.m(j) + 24) % D == 0]
    direct = {
        (c, b)
        for c in range(D) for b in range(D)
        if (row.s*b - row.t*c - 6) % D == 0
        and (m := row.A + c*c + b*b - 12)*(m + 24) % D == 0
    }
    assert direct == {(c % D, b % D) for c, b in map(row.bottom, root_shifts)}
    for j in root_shifts:
        even_shift = j if j % 2 == 0 else j + D
        c, b = row.bottom(even_shift)
        assert c % 2 == b % 2 == 0 and row.s*b - row.t*c == 6
        for k in (1, 7, -7, 49, -49):
            chart, q, Q, coefficient_gcd, argument = marked_argument(row, k, c, b)
            assert (F(k, D)*(row.x + j) - argument).denominator == 1
            assert (F(k, D)*(row.x + even_shift) - argument).denominator == 1
            if abs(k) == 7:
                assert gcd(k, q) == 7
                assert coefficient_gcd == (21 if chart == "s" else 14)
                assert gcd(6, q) == (3 if chart == "s" else 2)

    for phase in PHASES:
        base = gate_histogram(row, phase, 1).total()
        assert base > 0
        active = gate_histogram(row, phase, D)
        assert active == Counter({j: base for j in root_shifts})
        r17 = sum(row.m(j)*(row.m(j) + 24) % 17 == 0 for j in range(17))
        optional = gate_histogram(row, phase, D*17)
        assert optional == Counter({j: base*r17 for j in root_shifts})
        # The two original Brun coefficients have signs +1 and -1 at v >= 17.
        y17 = F(6, 11)
        for j in root_shifts:
            signed = F(active[j], 108*D) - y17*F(optional[j], 108*D*17)
            assert signed == (1 - y17*F(r17, 17))*F(active[j], 108*D)

    chart, q, Q, extra, _ = marked_argument(row, 7, *row.bottom(root_shifts[0]))
    print(f"{chart}-pivot q={q}, Q={Q}, D=65, k=7: "
          f"gcd(k,q)=7 and Weil coefficient gcd {gcd(6, q)} -> {extra}")
    return q, Q


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    result = 1
    p = 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            result = -result
            if n % p == 0:
                return 0
        p += 1
    return -result if n > 1 else result


def add_surd(output, n, multiplicity):
    square_root = next(s for s in range(isqrt(n), 0, -1) if n % (s*s) == 0)
    output[n//(square_root*square_root)] += multiplicity*square_root


def check_gcd_expansion():
    # Exact shared-pivot averaging identity with the actual tau(aq) weights.
    a, limit = 5, 84
    for k in (7, 14, 49, 98):
        assert gcd(k, D) == 1
        direct = Counter()
        expanded = Counter()
        for t in range(1, limit + 1):
            term = gcd(k, a*t)
            assert term == gcd(k, t)
            add_surd(direct, term, len(divisors(a*a*t)))
        for d in divisors(k):
            mass = sum(len(divisors(a*a*d*i)) for i in range(1, limit//d + 1))
            for e in divisors(d):
                add_surd(expanded, d//e, mobius(e)*mass)
        assert direct == expanded


def check_harmonics():
    for k in (-49, -7, 1, 7, 49):
        assert gcd(k, D) == 1
        for d in (5, 13, 17, 65, 85, 221, 65*17):
            h = F(108*d*k, D)
            assert (h.denominator == 1) == (d % D == 0)
            if d % D == 0:
                assert h == 108*k*(d//D)


def check_endpoints(row):
    for phase in PHASES:
        shift = next(j for j in range(108*D)
                     if (m := row.m(j)) % 216 == phase and m*(m + 24) % D == 0)
        atom = row.m(shift)
        cube = isqrt(isqrt(atom))
        while cube**3 < atom:
            cube += 1
        X, H = cube**3, cube**2
        assert F(X, 3) <= atom - H <= atom <= X
        assert atom == row.a0 + row.A*(row.x + shift)**2
        assert row.disk(shift, atom) and not row.disk(shift, atom - F(1, 3))
        assert int(row.disk(shift, atom)) - int(row.disk(shift, atom - H)) == 1
        assert int(row.disk(shift, atom + H)) - int(row.disk(shift, atom)) == 0
        assert int(row.disk(shift, atom + H - F(1, 3))) - int(
            row.disk(shift, atom - F(1, 3))
        ) == 1


def check_packet_exponents():
    k_power, y_power = F(1, 30), F(1, 12)
    rectangular = (
        F(7, 12) + k_power + y_power/2,
        F(7, 12) + 2*k_power,
        F(1, 6) + k_power,
        F(1, 3) + 2*k_power,
    )
    low_frequency = (F(7, 12) + F(3, 40), F(1, 6) + F(1, 20), F(1, 3) + F(1, 20))
    assert max(rectangular) == max(low_frequency) == F(2, 3) - F(1, 120)


def main():
    s_row = make_row(3675, 2)
    t_row = make_row(3, 4970)
    check_lifts_and_gates(s_row)
    q, Q = check_lifts_and_gates(t_row)
    # Nonreduced 25/65 is 5/13. Keeping D=65 gives a false gcd transport.
    assert gcd(25, D) == 5 and gcd(25, Q) == 25 and gcd(25, q) == 5
    check_gcd_expansion()
    check_harmonics()
    check_endpoints(s_row)
    check_packet_exponents()
    print("PASS: mixed D=65 marks, both signs and phases, original harmonics and optional signs")
    print("PASS: exact shared-pivot surd expansion, nonreduced control, both endpoint atoms")
    print("PASS: both packet schedules save X^(1/120) before logarithms")


if __name__ == "__main__":
    main()
