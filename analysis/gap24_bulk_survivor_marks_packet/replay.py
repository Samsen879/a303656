#!/usr/bin/env python3
"""Exact bulk-survivor controls at a genuine high middle frequency."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

P = 2333
X = 2**3072
H = 2**2048
PERIOD = 108*P


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    def __post_init__(self):
        assert self.s % 2 == 1 and self.t % 2 == 0 and gcd(self.s, self.t) == 1
        assert 2*self.s - 2*self.t == 6

    @property
    def A(self):
        return self.s**2 + self.t**2

    @property
    def x(self):
        return F(2*(self.s+self.t), self.A)

    @property
    def a0(self):
        return self.A + F(36, self.A) - 12

    def bottom(self, j):
        return 2+j*self.s, 2+j*self.t

    def m(self, j):
        c, b = self.bottom(j)
        return self.A+c*c+b*b-12

    def paired(self, j):
        c, b = self.bottom(j)
        return (self.s-b)**2+(self.t+c)**2, (self.s+b)**2+(self.t-c)**2

    def disk(self, j, endpoint):
        return self.A*(self.x+j)**2 <= endpoint-self.a0


def big_native():
    assert P % 4 == 1 and all(P % n for n in range(2, isqrt(P)+1))
    assert 108**2+1 == 5*P
    M = (isqrt(X)//2-11)//216
    residue = (-108-19)*pow(432, -1, P) % P
    M -= (M-residue) % P
    return Row(11+216*M, 8+216*M)


def check_bulk_and_quadratic(row):
    assert (row.s+row.t) % P == (-108) % P and row.A % P == 4
    assert 0 < row.x < F(1, 2)
    start = row.a0+F(row.A, 4)
    assert F(X, 3) <= start <= X and row.a0 <= start-H
    j = 108
    delta = row.x+j-F(1, 2)
    assert 0 < delta < PERIOD//2 and 4*P < delta**2 < 9*P
    assert row.m(j) % 216 == 181 and row.m(j) % P == 0
    assert row.paired(j) == (row.m(j), row.m(j)+24)
    assert row.m(j)-start == row.A*(delta+delta**2) > 108*row.A*delta

    # N^8 = 2^8181 at theta=11/3072, and p lies in [X^theta,2 X^theta].
    assert H**3 == X**2 and 2**11 <= P <= 2**12 and P**2 <= 2**33
    xi = 2**1023+F(1, P)
    assert 2**8181 <= xi**8 < 2**8189
    assert (108*xi).denominator != 1 and (PERIOD*xi).denominator == 1
    upper = F(7, 2)*2**1022
    assert upper**8 >= 2**8189
    for endpoint in (start, start+H):
        R = endpoint-row.a0
        # Squared lower bound for 4 lambda at B=H, hence at every smaller B.
        assert F(16*row.A, H**2)*R >= upper**2
    print("D=2333: actual bulk plateau at both endpoints with B=H")
    print("D=2333: nearest surviving j=108, between 2 sqrt(D) and 3 sqrt(D)")
    print("D=2333: exact quadratic displacement exceeds 108 times the linear scale")


def check_native_signed_lifts(row):
    for phase, j in ((181, 108), (73, 108+54*P)):
        assert row.m(j) % 216 == phase and row.m(j) % P == 0
        actual = [j+PERIOD*i for i in range(5)
                  if row.m(j+PERIOD*i)*(row.m(j+PERIOD*i)+24) % 5 == 0]
        roots = sum(row.m(i)*(row.m(i)+24) % 5 == 0 for i in range(5))
        assert len(actual) == roots
        assert all(row.m(lift) % 216 == phase and row.m(lift) % P == 0 for lift in actual)
        # Original coefficients at p and 5p have signs -1 and +1.
        original = -F(1, PERIOD) + F(2, 3)*F(len(actual), 5*PERIOD)
        assert original == (-1+F(2*roots, 15))/PERIOD < 0


def check_atom(row, j, phase):
    atom = row.m(j)
    assert atom % 216 == phase and atom*(atom+24) % P == 0
    assert F(X, 3) <= atom-H <= atom <= X
    assert row.disk(j, atom) and not row.disk(j, atom-F(1, 3))
    assert int(row.disk(j, atom))-int(row.disk(j, atom-H)) == 1
    assert int(row.disk(j, atom+H))-int(row.disk(j, atom)) == 0


def check_endpoints(big):
    check_atom(big, 0, 181)
    row = Row(11, 8)
    phase_mark = 46
    assert row.m(phase_mark) % 216 == 73
    split_mark = next(j for j in range(P) if row.m(j)*(row.m(j)+24) % P == 0)
    origin = phase_mark+108*((split_mark-phase_mark)*pow(108, -1, P) % P)
    center = isqrt(X//(2*row.A))
    j = center-(center-origin) % PERIOD
    check_atom(row, j, 73)


def check_powers():
    theta = F(11, 3072)
    assert 0 < 2*theta < F(1, 87)
    assert 3072*8*(F(1, 3)-theta/8) == 8181
    epsilon = theta/32
    powers = epsilon+theta/2, epsilon+F(2, 3)-theta/8
    assert max(powers) == F(2, 3)-3*theta/32


def main():
    row = big_native()
    check_bulk_and_quadratic(row)
    check_native_signed_lifts(row)
    check_endpoints(row)
    check_powers()
    print("PASS: both phase gates, signed optional fibers, half-open atoms, and packet exponents")


if __name__ == "__main__":
    main()
