#!/usr/bin/env python3
"""Exact real Pell values, physical conditions, and square/non-square controls."""
from math import isqrt


def product(a, b, modulus=None):
    x, z = a
    y, t = b
    result = x*y + 250*z*t, x*t + z*y
    return tuple(v % modulus for v in result) if modulus else result


def pell(n, modulus=None):
    result, power = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            result = product(result, power, modulus)
        power = product(power, power, modulus)
        n >>= 1
    return result


assert pell(12, 11) == (1, 0)
assert 10000 < 2**76 and 1210000 < 2**76
actual = 0
bits = []
for n in (152, 154, 156, 160, 168):
    X, Z = pell(n)
    assert X*X - 250*Z*Z == 1 and X % 10 == 1
    assert Z > 2**(26*n-6)
    biggest = 2**(n//8)
    pairs = [(1, 0), (0, 1), (1, 1), (3, -1), (-2, 3),
             (biggest, biggest-1), (biggest, 1-biggest)]
    for A, B in pairs:
        M = max(abs(A), abs(B))
        assert M >= 1 and M**8 <= 2**n
        r, w = A*A+10*B*B, 100*A*B
        assert 250*r*r-w*w == 250*(A*A-10*B*B)**2 > 0
        # Both coefficients of the exact Q(sqrt10) identity (1).
        assert 200000*500*r == 10000**2*(A*A+10*B*B)
        assert 200000*10*w == 2*10000**2*A*B
        H0 = max(r, abs(w), abs(2-A*A), abs(8-A*A), 1)
        assert H0 <= 100*M*M and H0*H0 <= 2**n
        assert Z > H0*H0 and Z > 22*H0
        choices = [(1, r*X+w*Z+2-A*A)]
        if n % 12 == 0:
            assert Z % 11 == 0
            choices.append((-1, 200*(Z//11)*Z+r*X+w*Z+8-A*A))
            Hp = max(11*r, abs(11*w), abs(52-11*A*A), 11)
            assert Hp <= 1100*M*M and Hp*Hp <= 2**n
        for s, R in choices:
            W = 100*Z**4+36*Z*Z+5
            assert R > 0 and R % 10 == (2*s) % 10
            assert 9*R*R <= 50*W-16
            assert R < (1 if s == 1 else 19)*Z*Z
            F = 11*R*R+s*(200*Z*Z+36)*R-16
            assert F > 0
            q = isqrt(F)
            assert q*q < F < (q+1)*(q+1)
            actual += 1
    bits.append((n, Z.bit_length()))

# A true signed-square and physical positive control, outside n>=152.
X, Z = pell(0)
R = X+1  # A=1,B=0.
F = 11*R*R+(200*Z*Z+36)*R-16
assert (X, Z, R, F) == (1, 0, 2, 100)
assert isqrt(F)**2 == F and F == (10*1)**2
assert R % 10 == 2 and 9*R*R <= 50*(100*Z**4+36*Z*Z+5)-16
print('PASS:', actual, 'actual physical signed non-square controls; exact n=0 physical square control')
print('Actual Pell Z bit lengths:', bits)
