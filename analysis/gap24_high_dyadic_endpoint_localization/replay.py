#!/usr/bin/env python3
"""Exact native arithmetic controls for the high dyadic gap-24 packet."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

D = 65
PHASES = (73, 181)
X = 2**672
H = 2**448
B = 2**420
N_TURN = 2**126
N_BULK = 2**238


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
        return self.A*(self.x+j)**2 <= endpoint-self.a0

    def represented_pair(self, j):
        c, b = self.bottom(j)
        return (self.s-b)**2 + (self.t+c)**2, (self.s+b)**2 + (self.t-c)**2


def large_native():
    m = (isqrt(X)//2 - 11)//216
    m -= (m - 5) % 65
    row = Row(11 + 216*m, 8 + 216*m, 2, 2)
    assert gcd(row.s, row.t) == 1 and row.s*row.b-row.t*row.c == 6
    assert row.m(0) % 216 == 181 and row.m(0)*(row.m(0)+24) % D == 0
    return row


def square_rational(value):
    return (isqrt(value.numerator)**2 == value.numerator
            and isqrt(value.denominator)**2 == value.denominator)


def check_retained_bands(row):
    assert H**3 == X**2 and B**8 == X**5 and 17**100 <= X
    assert N_TURN**16 == X**3 and N_BULK**48 == X**17 and D**96 < X
    turn_z = row.a0 + F(H, 2)
    bulk_z = F(3*X, 4) + F(1, 3)
    assert turn_z-H < row.a0 <= turn_z+H and row.a0 <= bulk_z-H
    for label, start, N in (("turning", turn_z, N_TURN), ("bulk", bulk_z, N_BULK)):
        assert F(X, 3) <= start <= X
        for endpoint in (start, start+H):
            R = endpoint-row.a0
            assert R > 0
            # The lower bound sqrt(A*R)/B alone puts [N,2N) in the flat band.
            assert F(row.A, B**2)*R >= F(N, 2)**2
            assert not square_rational(R/row.A)
        h = 108*D*N+1
        assert gcd(h, 108*D) == 1 and N <= F(h, 108*D) < 2*N
        print(f"{label}: exact real-start plateau at both endpoints, D=65, |xi| >= 2^{N.bit_length()-1}")


def active_histogram(row, phase, divisor):
    return Counter(j % (108*D) for j in range(108*divisor)
                   if (m := row.m(j)) % 216 == phase and m*(m+24) % divisor == 0)


def check_marks(row):
    for phase in PHASES:
        base = [j for j in range(108) if row.m(j) % 216 == phase]
        assert len(base) == 2 and (base[1]-base[0]) % 108 != 54
        for p in (5, 13):
            roots = [j for j in range(p) if row.m(j)*(row.m(j)+24) % p == 0]
            assert 0 < len(roots) < p
        native = active_histogram(row, phase, D)
        optional = active_histogram(row, phase, D*17)
        roots17 = sum(row.m(j)*(row.m(j)+24) % 17 == 0 for j in range(17))
        assert optional == Counter({j: count*roots17 for j, count in native.items()})
        for j in native:
            old = F(native[j], 108*D)
            weighted = old - F(6, 11)*F(optional[j], 108*D*17)
            assert weighted == old*(1-F(6*roots17, 11*17))
        for ell in (1, 5, 13, 65):
            period = 108*D//ell
            projected = Counter(j % period for j in native)
            assert max(projected.values()) <= ell
            assert all(row.m(j+period) % 216 == phase for j in native)
    period = 108*D//5
    # The projection can lose a split gate despite preserving the true phase.
    assert any(row.m(j)*(row.m(j)+24) % D != 0 and row.m(j) % 216 == 181
               for j in (period, 2*period, 3*period, 4*period))


def check_pullback_and_atoms(row):
    w = F(1, 4*N_TURN)
    radius = row.x+w
    endpoint = row.a0+row.A*radius**2
    assert F(X, 3) <= endpoint <= X and endpoint-H < row.a0
    assert 0 < endpoint-row.m(0) <= 2*row.A*radius*w+row.A*w*w
    assert row.x-radius == -w and w < 108//2
    assert row.represented_pair(0) == (row.m(0), row.m(0)+24)
    check_literal_atom(row, 0, 181)
    phase73 = Row(11, 8, 2, 2)
    base_shift = next(iter(active_histogram(phase73, 73, D)))
    center = isqrt(X//(2*phase73.A))
    shift = center - (center-base_shift) % (108*D)
    check_literal_atom(phase73, shift, 73)


def check_literal_atom(row, shift, phase):
    atom = row.m(shift)
    assert atom % 216 == phase and atom*(atom+24) % D == 0
    assert F(X, 3) <= atom-H <= atom <= X and row.disk(shift, atom)
    assert int(row.disk(shift, atom)) - int(row.disk(shift, atom-H)) == 1
    assert int(row.disk(shift, atom+H)) - int(row.disk(shift, atom)) == 0


def check_geometric_cancellation():
    # The progression phase e(n/4) gives signed cancellation at the high scale.
    # This algebraic control checks a single exponential of the disk transform.
    coeffs = [F(0) for _ in range(4)]
    for n in range(N_TURN, N_TURN+32):
        coeffs[n % 4] += F(1, n)
    real = coeffs[0]-coeffs[2]
    imag = coeffs[1]-coeffs[3]
    assert abs(real)+abs(imag) <= F(2, N_TURN)
    assert sum(coeffs) >= F(32, N_TURN+32)
    scale = F(31, 48)+F(1, 96)+F(1, 384)
    assert F(2, 3)-scale == F(1, 128)


def main():
    row = large_native()
    check_retained_bands(row)
    check_marks(row)
    check_pullback_and_atoms(row)
    check_geometric_cancellation()
    print("PASS: exact marked CRT, optional Brun signs, projected multiplicity and wrong-split control")
    print("PASS: native physical pullback and literal endpoint atoms, exact signed harmonic sum")


if __name__ == "__main__":
    main()
