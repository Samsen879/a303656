#!/usr/bin/env python3
"""Exact survivor-fiber and turning-packet controls."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

PHASES = (73, 181)
X = 2**1536
H = 2**1024
N = 2**255
Y = 2**12
P0 = 257
D_PACKET = 5*P0


@dataclass(frozen=True)
class Row:
    s: int
    t: int
    c: int = 2
    b: int = 2

    def __post_init__(self):
        assert self.s*self.b-self.t*self.c == 6 and gcd(self.s, self.t) == 1
        assert self.s % 2 == 1 and self.t % 2 == self.c % 2 == self.b % 2 == 0

    @property
    def A(self):
        return self.s**2 + self.t**2

    @property
    def x(self):
        return F(self.s*self.c + self.t*self.b, self.A)

    @property
    def a0(self):
        return self.A + F(36, self.A) - 12

    def m(self, j):
        c, b = self.c+j*self.s, self.b+j*self.t
        return self.A+c*c+b*b-12

    def pair(self, j):
        c, b = self.c+j*self.s, self.b+j*self.t
        return (self.s-b)**2+(self.t+c)**2, (self.s+b)**2+(self.t-c)**2

    def disk(self, j, endpoint):
        return self.A*(self.x+j)**2 <= endpoint-self.a0


def gate(row, D, phase):
    return {j for j in range(108*D)
            if (m := row.m(j)) % 216 == phase and m*(m+24) % D == 0}


def roots(row, r):
    return {j for j in range(r) if row.m(j)*(row.m(j)+24) % r == 0}


def check_small_native():
    row = Row(11, 8)
    D = 65
    for phase in PHASES:
        full = gate(row, D, phase)
        assert len(full) == 16
        for ell, expected in ((1, 1), (5, 2), (13, 4), (65, 8)):
            survivor = D//ell
            assert len(roots(row, ell)) == expected
            period = 108*survivor
            projected = Counter(j % period for j in full)
            assert projected == Counter({j: expected for j in gate(row, survivor, phase)})
            if ell > 1:
                assert expected < ell
            value_classes = {m for m in range(survivor) if m*(m+24) % survivor == 0}
            assert len(value_classes) == {1: 1, 5: 2, 13: 2, 65: 4}[survivor]
            assert all(row.m(j) % survivor in value_classes for j in projected)
            if survivor > 1:
                assert any(row.m(j) % 216 == phase and j not in projected for j in range(period))
        assert any((j+108*13) % (108*D) not in full for j in full)

        # Degree two and degree three terms have original Brun signs +1 and -1.
        optional = Counter(j % (108*D) for j in gate(row, 17*D, phase))
        assert optional == Counter({j: 4 for j in full})
        for j in full:
            signed = F(1, 108*D) - F(6, 11)*F(optional[j], 108*D*17)
            assert signed == F(163, 187)*F(1, 108*D)
    print("D=65: projected fibers are 1, 2, 4, 8 at ell=1,5,13,65 in both phases")
    print("D=65: exact optional signed contraction 163/187; phase-only and full-D projection controls")


def check_packet():
    assert P0 % 4 == 1 and all(P0 % j for j in range(2, isqrt(P0)+1))
    assert 256 <= P0 <= 512 and D_PACKET <= Y
    assert 256**192 == X and Y**128 == X and H**3 == X**2
    assert N**1536 == X**255 and (2*N)**16 < X**3

    base = (isqrt(X)//2-11)//216
    base -= (base-525) % D_PACKET
    row = Row(11+216*base, 8+216*base)
    atom = row.m(0)
    assert atom % 216 == 181 and atom*(atom+24) % D_PACKET == 0
    start = row.a0+F(H, 2)
    assert F(X, 3) <= start <= X and start-H < row.a0 <= start+H
    for endpoint in (start, start+H):
        assert 0 < endpoint-row.a0 <= 2*H
        # At B=H this lower bound on the scale is enough, and every smaller B improves it.
        assert F(row.A, H) >= F(N, 2)**2
    xi = N+F(1, D_PACKET)
    k = 108*D_PACKET*xi
    assert k.denominator == 1 and gcd(k.numerator, D_PACKET) == 1
    assert N <= xi < 2*N
    assert all((108*d*xi).denominator != 1 for d in (1, 5, P0))
    assert (108*D_PACKET*xi).denominator == 1

    survivor = D_PACKET//P0
    period = 108*survivor
    fiber = [period*i for i in range(P0)
             if row.m(period*i)*(row.m(period*i)+24) % D_PACKET == 0]
    assert len(fiber) == len(roots(row, P0)) < P0
    assert all(row.m(j) % 216 == 181 and row.m(j)*(row.m(j)+24) % survivor == 0
               for j in fiber)
    # Compare 1/N with the exact squared balancing scales for two projections.
    assert F(1, N*N) <= F(survivor*H, X) and F(1, N*N) > F(H, X)

    distance = F(1, 4*N)
    radius = row.x+distance
    endpoint = row.a0+row.A*radius**2
    assert F(X, 3) <= endpoint <= X and endpoint-H < row.a0
    assert 0 < endpoint-atom <= 2*row.A*radius*distance+row.A*distance**2
    assert row.pair(0) == (atom, atom+24)
    check_atom(row, 0, 181, D_PACKET)

    phase73_row = Row(11, 8)
    shift0 = next(iter(gate(phase73_row, 65, 73)))
    center = isqrt(X//(2*phase73_row.A))
    shift = center-(center-shift0) % (108*65)
    check_atom(phase73_row, shift, 73, 65)
    print(f"D={D_PACKET} with p0={P0}: exact turning plateau at |xi| between 2^255 and 2^256")
    print(f"D={D_PACKET}: shared-prime projection has {len(fiber)} lifts out of {P0}")


def check_atom(row, shift, phase, D):
    atom = row.m(shift)
    assert atom % 216 == phase and atom*(atom+24) % D == 0
    assert F(X, 3) <= atom-H <= atom <= X
    assert row.disk(shift, atom) and not row.disk(shift, atom-F(1, 3))
    assert int(row.disk(shift, atom)) - int(row.disk(shift, atom-H)) == 1
    assert int(row.disk(shift, atom+H)) - int(row.disk(shift, atom)) == 0


def check_power_budget():
    theta = F(1, 192)
    n_power = F(1, 6)-theta/8
    y_power, epsilon = 3*theta/2, theta/32
    first = epsilon+y_power-theta
    second = epsilon+F(5, 6)+y_power/2-n_power-theta
    assert max(first, second) == F(2, 3)-3*theta/32
    assert 255 == 1536*n_power and 12 == 1536*y_power


def main():
    check_small_native()
    check_packet()
    check_power_budget()
    print("PASS: original harmonics, both literal endpoint equalities, balancing-scale and power controls")


if __name__ == "__main__":
    main()
