#!/usr/bin/env python3
"""Exact controls for the signed two-endpoint semiprime packets."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt

PHASES = (73, 181)
PAIRS = ((257, 269), (277, 281))
X = 2**1536
H = 2**1024
P = 256
NT = 2**248
NB = 2**504


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    def __post_init__(self):
        assert self.s % 2 == 1 and self.t % 2 == 0
        assert gcd(self.s, self.t) == 1 and 2*(self.s-self.t) == 6

    @property
    def A(self):
        return self.s**2+self.t**2

    @property
    def x(self):
        return F(2*(self.s+self.t), self.A)

    @property
    def a0(self):
        return self.A+F(36, self.A)-12

    def m(self, j):
        return self.A+(2+j*self.s)**2+(2+j*self.t)**2-12

    def disk(self, j, endpoint):
        return self.A*(self.x+j)**2 <= endpoint-self.a0


def affine_row(scale):
    offset = (scale-11)//216
    return Row(11+216*offset, 8+216*offset)


def crt(a, q, b, p):
    return a+q*((b-a)*pow(q, -1, p) % p)


def local_roots(row, p):
    return tuple(j for j in range(p) if row.m(j)*(row.m(j)+24) % p == 0)


def marks(row, phase, p, q):
    base = tuple(j for j in range(108) if row.m(j) % 216 == phase)
    left, right = local_roots(row, p), local_roots(row, q)
    assert base and 0 < len(left) < p and 0 < len(right) < q
    return {
        crt(crt(j, 108, u, p), 108*p, w, q)
        for j in base for u in left for w in right
    }


def check_native_signs(row):
    used = set()
    for p, q in PAIRS:
        for prime in (p, q):
            assert prime not in used and P <= prime <= 2*P and prime % 4 == 1
            assert all(prime % j for j in range(2, isqrt(prime)+1))
            used.add(prime)
        D = p*q
        for phase in PHASES:
            full = marks(row, phase, p, q)
            for ell, factors in ((1, ()), (p, (p,)), (q, (q,)), (D, (p, q))):
                r0 = D//ell
                projected = Counter(j % (108*r0) for j in full)
                multiplicity = 1
                for prime in factors:
                    multiplicity *= len(local_roots(row, prime))
                assert set(projected.values()) == {multiplicity}
                assert all(row.m(j) % 216 == phase and row.m(j)*(row.m(j)+24) % r0 == 0
                           for j in projected)
            j = min(full)
            lifts = [j+108*D*i for i in range(17)
                     if row.m(j+108*D*i)*(row.m(j+108*D*i)+24) % 17 == 0]
            r17 = len(local_roots(row, 17))
            assert len(lifts) == r17
            assert all(row.m(i) % 216 == phase and row.m(i)*(row.m(i)+24) % D == 0
                       for i in lifts)
            # Degree two and degree three have opposite original Brun signs.
            signed = F(1, 108*D)-F(6, 11)*F(len(lifts), 108*D*17)
            assert signed == (1-F(6*r17, 11*17))/ (108*D)


def check_mode(N, p, q):
    D = p*q
    xi = N+F(D-1, 4*D)
    k = 108*D*xi
    assert k.denominator == 1 and gcd(k.numerator, D) == 1 and N <= xi < 2*N
    assert all((108*d*xi).denominator != 1 for d in (1, p, q))
    return xi


def check_true_bulk(row):
    delta = F(H, row.A)
    F0, F1 = (1-delta)/2, (1+delta)/2
    Z = row.a0+row.A*F0**2
    assert F(X, 3) <= Z <= X and row.a0 <= Z-H
    assert row.a0+row.A*F1**2 == Z+H and F1-F0 == delta > 0
    assert row.A*F0 > NB*H
    for p, q in PAIRS:
        xi = check_mode(NB, p, q)
        assert xi*delta < F(1, 64)
        for radius in (F0, F1):
            # Both individual sine terms are bounded away from zero.
            assert F(1, 16) < (xi*radius) % 1 < F(3, 16)
    print("bulk: exact endpoint separation H/A, nonzero individual terms, xi*(F1-F0) < 1/64")


def check_turning(row):
    S = F(3, 2**256)
    delta = F(H, row.A)/S
    F0, F1 = (S-delta)/2, (S+delta)/2
    Z = row.a0+row.A*F0**2
    assert F(X, 3) <= Z <= X and Z-H < row.a0 < Z
    assert F0 > 0 and row.a0+row.A*F1**2 == Z+H and F1-F0 == delta
    assert row.A >= F(NT**2*H, 4)
    for p, q in PAIRS:
        xi = check_mode(NT, p, q)
        assert xi*F1 < F(1, 4) and xi*delta < F(1, 64)

    crossing = row.a0-F(H, 2)
    assert F(X, 3) <= crossing <= X and crossing-H < row.a0 <= crossing+H
    assert crossing < row.a0 and crossing+H-row.a0 == F(H, 2)
    assert F(NT**2*H, 2*row.A) < F(1, 128**2)
    print("turning: both disks and the empty-lower branch at exact real starts")


def check_low_product_bulk():
    row = affine_row(2**759)
    Z = F(3*X, 4)+F(1, 3)
    assert F(X, 3) <= Z <= X and row.a0 <= Z-H
    W_squared = row.A*(Z-row.a0)
    threshold = NB*H
    assert F(threshold**2, 4) < W_squared < threshold**2
    print("bulk small-product branch: exact W < NH and nonempty literal plateau")


def check_atoms():
    row = Row(11, 8)
    p, q = PAIRS[0]
    D = p*q
    center = isqrt(X//(2*row.A))
    for phase in PHASES:
        mark = min(marks(row, phase, p, q))
        shift = center-(center-mark) % (108*D)
        atom = row.m(shift)
        assert atom % 216 == phase and atom*(atom+24) % D == 0
        assert F(X, 3) <= atom-H <= atom <= X
        assert row.disk(shift, atom) and not row.disk(shift, atom-F(1, 3))
        assert int(row.disk(shift, atom))-int(row.disk(shift, atom-H)) == 1
        assert int(row.disk(shift, atom+H))-int(row.disk(shift, atom)) == 0


def main():
    assert (2**1280)//NT == X//NB == H*P
    row = affine_row(2**767)
    check_native_signs(row)
    check_true_bulk(row)
    check_turning(row)
    check_low_product_bulk()
    check_atoms()
    print("PASS: pairwise-coprime semiprimes, signed optional lifts, both phases and endpoint atoms")


if __name__ == "__main__":
    main()
