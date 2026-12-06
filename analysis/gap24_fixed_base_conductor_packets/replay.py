#!/usr/bin/env python3
"""Exact marked-base controls for fixed conductors in the gap-24 packet."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

PHASES = (73, 181)
BASES = tuple(b for b in range(1, 109) if 108 % b == 0)
D = 65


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

    def bottom(self, j):
        return self.c + j*self.s, self.b + j*self.t

    def m(self, j):
        c, b = self.bottom(j)
        return self.A + c*c + b*b - 12

    def disk(self, j, endpoint):
        a0 = self.A + F(36, self.A) - 12
        return self.A*(self.x + j)**2 <= endpoint - a0


def crt(a, modulus_a, b, modulus_b):
    return a + modulus_a*((b-a)*pow(modulus_a, -1, modulus_b) % modulus_b)


def base_shifts(row, alpha):
    return [j for j in range(108) if row.m(j) % 216 == alpha]


def split_shifts(row, modulus):
    return [j for j in range(modulus) if row.m(j)*(row.m(j) + 24) % modulus == 0]


def check_marked_phase(row, conductor, D, k, base_mark, split_mark, j):
    if abs(row.s) >= abs(row.t):
        signed_q, u, slot = row.s, row.t, 0
        smooth = F(6*k*u, conductor*D*signed_q*row.A)
    else:
        signed_q, u, slot = row.t, row.s, 1
        smooth = F(-6*k*u, conductor*D*signed_q*row.A)
    q = abs(signed_q)
    orientation = 1 if signed_q > 0 else -1
    a = gcd(D, q)
    coprime_split = D//a
    shared_base = 1
    for prime, maximum in ((2, 4), (3, 27)):
        if q % prime == 0:
            shared_base *= gcd(conductor, maximum)
    coprime_base = conductor//shared_base
    Q, M = shared_base*a*q, coprime_base*coprime_split
    assert gcd(Q, M) == 1 and Q*M == conductor*D*q and gcd(u, Q) == 1

    c, b = row.bottom(j)
    assert c % 2 == b % 2 == 0 and row.s*b-row.t*c == 6
    w = crt(base_mark[1-slot] % shared_base, shared_base, split_mark[1-slot] % a, a)
    J = row.s*w - 6 if slot == 0 else 6 + row.t*w
    z = (c, b)[slot]
    assert z % Q == J*pow(u, -1, Q) % Q
    N = k*orientation*pow(M, -1, Q)*J
    assert gcd(N, Q) == gcd(k*J, shared_base*q)
    assert gcd(N, Q) <= shared_base*gcd(6*k, q)
    argument = F(N*pow(u, -1, Q), Q) + smooth
    if coprime_base > 1:
        argument += F(k*orientation*pow(Q*coprime_split, -1, coprime_base)
                      *(base_mark[slot] % coprime_base), coprime_base)
    if coprime_split > 1:
        argument += F(k*orientation*pow(Q*coprime_base, -1, coprime_split)
                      *(split_mark[slot] % coprime_split), coprime_split)
    assert (F(k, conductor*D)*(row.x+j) - argument).denominator == 1


def check_row(row, D):
    assert gcd(row.s, row.t) == 1 and row.s % 2 and row.t % 2 == 0
    assert row.c % 2 == row.b % 2 == 0 and row.s*row.b - row.t*row.c == 6
    for alpha in PHASES:
        # Independent determinant-matrix census modulo 216.
        marks = {
            (c, b) for c in range(0, 216, 2) for b in range(0, 216, 2)
            if (row.s*b-row.t*c-6) % 216 == 0
            and (row.A + c*c + b*b - 12) % 216 == alpha
        }
        phases = base_shifts(row, alpha)
        assert phases and all(j % 2 == 0 for j in phases)
        base_j = phases + [j+108 for j in phases]
        assert marks == {(c % 216, b % 216) for c, b in map(row.bottom, base_j)}
        active_j = split_shifts(row, D)
        lifted = Counter()
        for j0 in base_j:
            for jd in active_j:
                j = crt(j0, 216, jd, D)
                assert row.m(j) % 216 == alpha and row.m(j)*(row.m(j) + 24) % D == 0
                lifted[j % (108*D)] += 1
                c0, cd = row.bottom(j0), row.bottom(jd)
                for conductor in BASES:
                    for k in (-7, -1, 1, 7):
                        assert gcd(k, conductor*D) == 1
                        check_marked_phase(row, conductor, D, k, c0, cd, j)
        native = Counter({j: 2 for j in range(108*D)
                          if (m := row.m(j)) % 216 == alpha and m*(m+24) % D == 0})
        assert lifted == native


def cyclotomic_value(conductor, angles):
    polys = {
        4: {0: 1, 2: 1},
        9: {0: 1, 3: 1, 6: 1},
        27: {0: 1, 9: 1, 18: 1},
        108: {0: 1, 18: -1, 36: 1},
    }
    poly = polys[conductor]
    degree = max(poly)
    coeffs = [0]*conductor
    for angle in angles:
        coeffs[angle % conductor] += 1
    for i in range(conductor-1, degree-1, -1):
        top = coeffs[i]
        for shift, value in poly.items():
            coeffs[i-degree+shift] -= top*value
    return tuple(coeffs[:degree])


def check_amplitudes(t_row, s_row, full_shared):
    assert tuple(len(split_shifts(t_row, p)) for p in (5, 13)) == (3, 4)
    assert base_shifts(t_row, 73) == [16, 24]
    assert base_shifts(t_row, 181) == [70, 78]
    for b, angles in ((4, [0, 0]), (27, [26, 12]), (108, [80, 12])):
        twist = pow(D, -1, b)
        lead = cyclotomic_value(b, [twist*j for j in base_shifts(t_row, 73)])
        other = cyclotomic_value(b, [twist*j for j in base_shifts(t_row, 181)])
        assert lead == cyclotomic_value(b, angles) and any(lead)
        assert other == tuple((1 if b == 27 else -1)*c for c in lead)
    for row in (s_row, full_shared):
        assert row.A % 3 == 1
        for alpha in PHASES:
            gate = base_shifts(row, alpha)
            assert {(j+36) % 108 for j in gate} == set(gate)
            for b in (27, 108):
                assert not any(cyclotomic_value(b, [pow(D, -1, b)*j for j in gate]))
    for alpha in PHASES:
        assert cyclotomic_value(9, [pow(D, -1, 9)*j for j in base_shifts(s_row, alpha)]) == (
            cyclotomic_value(9, [1, 1, 1, 7, 7, 7])
        )
    print("nonzero mixed base marks: b=4 gives +2/-2; b=108 gives z^80+z^12 in phase 73")
    print("shared 3-part: b=9 gives 3(z+z^7); primitive 27 and 108 vanish on A=1 mod 3")


def check_digits(t_row, s_row):
    local = split_shifts(t_row, D)[0]
    j73 = crt(base_shifts(t_row, 73)[0], 108, local, D)
    j181 = j73 + 54*D
    assert j73 % D == j181 % D and t_row.m(j181) % 216 == 181
    step = t_row.bottom(j181)[1] - t_row.bottom(j73)[1]
    aq = gcd(D, t_row.t)*t_row.t
    assert step % aq == 0 and step % (4*aq) == 2*aq
    local = split_shifts(s_row, D)[0]
    j, other = (crt(j0, 108, local, D) for j0 in (2, 14))
    step = s_row.bottom(other)[0] - s_row.bottom(j)[0]
    aq = gcd(D, s_row.s)*s_row.s
    assert step % aq == 0 and step % (9*aq) != 0


def check_optional_harmonics_and_endpoints(row):
    p = 17
    roots = len(split_shifts(row, p))
    for alpha in PHASES:
        gate_D = Counter(j for j in range(108*D)
                         if (m := row.m(j)) % 216 == alpha and m*(m+24) % D == 0)
        gate_Dp = Counter(j % (108*D) for j in range(108*D*p)
                          if (m := row.m(j)) % 216 == alpha and m*(m+24) % (D*p) == 0)
        assert gate_Dp == Counter({j: n*roots for j, n in gate_D.items()})
        for j in gate_D:
            base = F(gate_D[j], 108*D)
            signed = base - F(6, 11)*F(gate_Dp[j], 108*D*p)
            assert signed == (1-F(6*roots, 11*p))*base
        j = next(iter(gate_D))
        atom = row.m(j)
        cube = isqrt(isqrt(atom))
        while cube**3 < atom:
            cube += 1
        X, H = cube**3, cube**2
        assert F(X, 3) <= atom-H <= atom <= X
        assert row.disk(j, atom) and not row.disk(j, atom-F(1, 3))
        assert int(row.disk(j, atom)) - int(row.disk(j, atom-H)) == 1
        assert int(row.disk(j, atom+H)) - int(row.disk(j, atom)) == 0

    for b in BASES:
        for k in (-7, -1, 1, 7):
            for d in (1, 5, 13, 17, D, D*p):
                h = F(108*d*k, b*D)
                assert (h.denominator == 1) == (d % D == 0)
                if d % D == 0:
                    assert h == (108//b)*k*(d//D)


def main():
    t_row = Row(11, 1520, 8, 1106)
    s_row = Row(435, 2, 432, 2)
    full_shared = Row(7, 450, 4, 258)
    for row in (t_row, s_row, full_shared):
        check_row(row, D)
    check_row(t_row, 1)
    check_amplitudes(t_row, s_row, full_shared)
    check_digits(t_row, s_row)
    check_optional_harmonics_and_endpoints(t_row)
    print("PASS: fixed-base digits in both pivot charts, all b | 108, both signs and phases")
    print("PASS: even base marks, signed optional 17, original harmonics and endpoint atoms")


if __name__ == "__main__":
    main()
