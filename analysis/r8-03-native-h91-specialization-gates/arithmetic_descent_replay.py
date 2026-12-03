#!/usr/bin/env python3
"""Independent exact 37-box Euclidean certificate and arithmetic gate replay.

No third-party modules; the certificate contains closed rectangles, not samples.
"""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json


ROOT = Path(__file__).resolve().parent
BOXES = json.loads((ROOT/'euclidean_11_boxes.json').read_text())['boxes']


def square_interval(lo, hi):
    assert lo <= hi
    minimum = 0 if lo <= 0 <= hi else min(lo*lo, hi*hi)
    return minimum, max(lo*lo, hi*hi)


def verify_box_certificate():
    assert len(BOXES) == 37
    fine = max(row[2] for row in BOXES)
    assert fine == 6
    size = 1 << (fine-1)
    coverage = [[0]*size for _ in range(size)]
    cap = F(0)
    for i, j, d, m, n in BOXES:
        den = 1 << d
        assert 0 <= i < den//2 and 0 <= j < den//2
        x0, x1 = square_interval(i-m*den, i+1-m*den)
        y0, y1 = square_interval(j-n*den, j+1-n*den)
        low, high = x0-11*y1, x1-11*y0
        assert -den*den < low <= high < den*den
        cap = max(cap, F(abs(low), den*den), F(abs(high), den*den))
        scale = 1 << (fine-d)
        for x in range(i*scale, (i+1)*scale):
            for y in range(j*scale, (j+1)*scale):
                coverage[x][y] += 1
    assert cap == F(127, 128)
    assert all(c == 1 for row in coverage for c in row)
    print('PASS: 37 closed rectangles cover [0,1/2]^2; uniform norm bound 127/128')


def mul(a, b):
    x, y = a
    z, w = b
    return x*z+11*y*w, x*w+y*z


def norm(a):
    return a[0]*a[0]-11*a[1]*a[1]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def divide(a, b):
    nb = norm(b)
    assert nb
    num = mul(a, (b[0], -b[1]))
    return F(num[0], nb), F(num[1], nb)


def nearest(v):
    w = v + F(1, 2)
    return w.numerator // w.denominator


def euclidean_quotient(a, b):
    x, y = divide(a, b)
    m0, n0 = nearest(x), nearest(y)
    xx, yy = x-m0, y-n0
    sx, sy = (-1 if xx < 0 else 1), (-1 if yy < 0 else 1)
    xx, yy = abs(xx), abs(yy)
    for i, j, d, m, n in BOXES:
        den = 1 << d
        if F(i, den) <= xx <= F(i+1, den) and F(j, den) <= yy <= F(j+1, den):
            out = (m0+sx*m, n0+sy*n)
            remainder = sub(a, mul(out, b))
            assert abs(norm(remainder)) < abs(norm(b))
            return out
    raise AssertionError('coverage failure')


def egcd(a, b):
    # Independent algebraic checks of the Bezout certificate accompany descent.
    aa, bb = a, b
    sa, ta, sb, tb = (1, 0), (0, 0), (0, 0), (1, 0)
    while bb != (0, 0):
        q = euclidean_quotient(aa, bb)
        aa, bb = bb, sub(aa, mul(q, bb))
        sa, sb = sb, sub(sa, mul(q, sb))
        ta, tb = tb, sub(ta, mul(q, tb))
    assert tuple(x+y for x, y in zip(mul(sa, a), mul(ta, b))) == aa
    assert all(v.denominator == 1 for v in divide(a, aa)+divide(b, aa))
    return aa, sa, ta


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))


def factor(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def norm_prime(p):
    assert prime(p) and p % 4 == 1
    r = next(a for a in range(p) if (a*a-11) % p == 0)
    delta, _, _ = egcd((p, 0), (r, 1))
    assert norm(delta) == p
    if delta[0] < 0:
        delta = tuple(-x for x in delta)
    assert delta[0] > 0 and delta[0]**2 > 11*delta[1]**2
    return delta


def elementary_norm_construction():
    controls = []
    for p in (5, 37, 97, 1621, 1721):
        z = norm_prime(p)
        controls.append((p, z))
    # Original polynomial at the already known auxiliary Z=12.
    # This is explicitly not a frozen index or an additional protected positive.
    Z = 12
    W = 100*Z**4+36*Z*Z+5
    assert W == 1390**2+383**2
    theta = (1, 0)
    fac = factor(W)
    for p, e in fac:
        assert prime(p)
        if p % 4 == 3:
            assert e % 2 == 0
            term = (p**(e//2), 0)
        else:
            term = (1, 0)
            pi = norm_prime(p)
            for _ in range(e):
                term = mul(term, pi)
        theta = mul(theta, term)
    assert norm(theta) == W and theta[0] > 0
    print('PASS: constructive Euclidean gcd norm-prime controls', controls)
    print('AUXILIARY ONLY: Z=12, factorization', fac, 'real quadratic norm', theta)


def conditional_hidden_prime_controls():
    # Exact mutations distinguishing the two split behaviours of K/Q.
    p = 10531
    assert prime(p) and p % 4 == 3
    assert pow(10, (p-1)//2, p) == p-1
    assert pow(11, (p-1)//2, p) == p-1
    assert 321**2-110*29**2 == p
    for p in (3, 5399):
        assert prime(p) and p % 4 == 3
        assert pow(10, (p-1)//2, p) == 1
        assert pow(11, (p-1)//2, p) == p-1
    print('PASS: relative-norm blind control 10531; detected-place controls 3 and 5399')


if __name__ == '__main__':
    verify_box_certificate()
    elementary_norm_construction()
    conditional_hidden_prime_controls()
    print('SCOPE: arithmetic equivalence and conditional all-prime gate; no new frozen witness')
