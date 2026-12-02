#!/usr/bin/env python3
"""Exact near and far projection controls on a native dense bulk block."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

X = 2**1152
H = 2**768
B = 2**765
N_SQUARED = 2**771
P = 64
PHASES = (73, 181)
PRIMES = tuple(p for p in range(65, 129, 4)
               if all(p % q for q in range(2, isqrt(p)+1)))
PAIRS = tuple(combinations(PRIMES, 2))


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    def __post_init__(self):
        assert self.s % 2 == 1 and self.t % 2 == 0 and gcd(self.s, self.t) == 1
        assert 2*(self.s-self.t) == 6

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


def crt(a, q, b, p):
    return a+q*((b-a)*pow(q, -1, p) % p)


def native_row():
    residue, modulus = 0, 1
    for p in PRIMES:
        i = next(i for i in range(1, p) if (i*i+1) % p == 0)
        residue = crt(residue, modulus, (i-19)*pow(432, -1, p) % p, p)
        modulus *= p
    z = (isqrt(X)//2-11)//216
    z -= (z-residue) % modulus
    row = Row(11+216*z, 8+216*z)
    assert row.m(0) % 216 == 181 and row.m(0) % prod(PRIMES) == 0
    return row


def base_shifts(row, phase):
    return [j for j in range(108) if row.m(j) % 216 == phase]


def roots(row, p):
    return [j for j in range(p) if row.m(j)*(row.m(j)+24) % p == 0]


def nearest(residue, period, center):
    low = residue + period*((center-residue)//period)
    return min((low, low+period), key=lambda j: (abs(j-center), j))


def check_native_plateau(row, start):
    assert F(X, 3) <= start <= X and row.a0 <= start-H
    assert P**192 == X and H**3 == X**2 and B**128 == X**85
    for endpoint in (start, start+H):
        R = endpoint-row.a0
        assert R > 0 and 16*F(row.A, B*B)*R > 4*N_SQUARED
    radius1_squared = (start+H-row.a0)/row.A
    assert (isqrt(radius1_squared.numerator)**2 != radius1_squared.numerator
            or isqrt(radius1_squared.denominator)**2 != radius1_squared.denominator)
    for p, q in PAIRS:
        D = p*q
        assert 0 < len(roots(row, p)) < p and 0 < len(roots(row, q)) < q
        xi = 2**386+F(1, D)
        assert N_SQUARED <= xi**2 < 4*N_SQUARED
        assert (108*D*xi).denominator == 1 and (108*q*xi).denominator != 1
    print("complete D block: exact nonempty bulk plateau at both physical endpoints")


def residue_count(lo, hi, residue, modulus):
    return (hi-residue)//modulus - ((lo-residue)//modulus)


def verify_near_window(row, phase, j, survivor, center, start):
    w = abs(j-center)
    assert w <= 1
    width = row.A*(w+w*w)  # Lower radius is exactly 1/2.
    m = row.m(j)
    assert start-width <= m <= start+width
    value_roots = [0]
    modulus = 1
    for p in survivor:
        value_roots = [crt(a, modulus, b, p) for a, b in product(value_roots, (0, -24))]
        modulus *= p
    classes = {crt(phase, 216, a, modulus) for a in value_roots}
    assert len(classes) == 2**len(survivor)
    assert m % (216*modulus) in classes
    # Lower endpoint made strictly smaller to retain a possible equality in the count.
    count = sum(residue_count(start-width-1, start+width, a, 216*modulus) for a in classes)
    assert count >= 1


def check_collective(row, start):
    values = {p: roots(row, p) for p in PRIMES}
    near_hits, far_hits = 0, 0
    for phase in PHASES:
        for sign in (-1, 1):
            center = -row.x+F(sign, 2)
            pooled = defaultdict(F)
            for p, q in PAIRS:
                D = p*q
                marks = {crt(crt(a, 108, u, p), 108*p, v, q)
                         for a, u, v in product(base_shifts(row, phase), values[p], values[q])}
                for ell in (1, p, q, D):
                    r0 = D//ell
                    period = 108*r0
                    survivor = tuple(r for r in (p, q) if r0 % r == 0)
                    for mark in marks:
                        j = nearest(mark % period, period, center)
                        m = row.m(j)
                        assert m > 0 and m % 216 == phase and m*(m+24) % r0 == 0
                        pooled[j] += F(1, ell)
                        if abs(j-center) <= 1:
                            verify_near_window(row, phase, j, survivor, center, start)
                            near_hits += 1
                        else:
                            far_hits += 1
            # Rebuild all three survivor cases from actual paired-norm divisibility.
            for j, mass in pooled.items():
                paired = row.m(j)*(row.m(j)+24)
                live = [p for p in PRIMES if paired % p == 0]
                two = sum(nearest(j % (108*p*q), 108*p*q, center) == j
                          for p, q in combinations(live, 2))
                one = sum(F(len(values[q]), q) for p in live for q in PRIMES
                          if q != p and nearest(j % (108*p), 108*p, center) == j)
                zero = sum(F(len(values[p])*len(values[q]), p*q) for p, q in PAIRS) if (
                    nearest(j % 108, 108, center) == j
                ) else 0
                assert mass == two+one+zero
    assert near_hits and far_hits
    print(f"both phases and exponentials: {near_hits} near marks, {far_hits} far marks")


def check_far_control(row, start):
    p, q = PAIRS[0]
    D = p*q
    S = row.s+row.t
    r = crt(0, 108, -S % D, D)
    j = nearest(r, 108*D, F(1, 2)-row.x)
    assert (j*j+1) % D == 0 and abs(j) >= isqrt(D-1)
    assert row.m(j) % 216 == 181 and row.m(j) % D == 0
    delta = abs(row.x+j-F(1, 2))
    assert delta > 2 and row.m(j)-start >= row.A*(delta**2-delta) > X
    print("far control: genuine survivor in phase 181 pulls back outside the O(X) near scale")


def check_signed_and_atoms(row):
    p, q = PAIRS[0]
    D = p*q
    for phase in PHASES:
        j0 = crt(crt(base_shifts(row, phase)[0], 108, roots(row, p)[0], p),
                 108*p, roots(row, q)[0], q)
        r17 = len(roots(row, 17))
        count = sum(row.m(j0+108*D*i)*(row.m(j0+108*D*i)+24) % 17 == 0 for i in range(17))
        assert count == r17
        assert F(1, 108*D)-F(6, 11)*F(count, 108*D*17) == (
            (1-F(6*r17, 11*17))/(108*D)
        )

        small = Row(11, 8)
        mark = crt(crt(base_shifts(small, phase)[0], 108, roots(small, p)[0], p),
                   108*p, roots(small, q)[0], q)
        center = isqrt(X//(2*small.A))
        j = center-(center-mark) % (108*D)
        m = small.m(j)
        assert F(X, 3) <= m-H <= m <= X and m % 216 == phase and m*(m+24) % D == 0
        assert int(small.disk(j, m))-int(small.disk(j, m-H)) == 1
        assert int(small.disk(j, m+H))-int(small.disk(j, m)) == 0


def main():
    row = native_row()
    start = row.a0+F(row.A, 4)
    check_native_plateau(row, start)
    check_collective(row, start)
    check_far_control(row, start)
    check_signed_and_atoms(row)
    assert F(1, 768) == F(1, 96)/8
    print("PASS: complete 15-semiprime block, signed optional lifts and literal endpoint atoms")


if __name__ == "__main__":
    main()
