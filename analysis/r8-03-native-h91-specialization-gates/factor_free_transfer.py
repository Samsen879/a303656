#!/usr/bin/env python3
"""Factor-free rational real-norm <-> integer Gaussian-norm conversion.

All output identities are exact. The supplied fixtures are nonfrozen controls.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from runpy import run_path

_ring = run_path(str(Path(__file__).with_name('arithmetic_descent_replay.py')),
                 run_name='exact_real_quadratic_arithmetic')
egcd, divide, mul, norm, nearest, verify_box_certificate = (
    _ring[name] for name in ('egcd', 'divide', 'mul', 'norm', 'nearest',
                            'verify_box_certificate'))


def integralize(alpha, denominator):
    """Given N(alpha)/denominator^2 positive integral, preserve that norm."""
    assert denominator > 0
    target, rem = divmod(norm(alpha), denominator*denominator)
    assert rem == 0 and target > 0
    g, _, _ = egcd(alpha, (denominator, 0))
    a, b = divide(alpha, g), divide((denominator, 0), g)
    assert all(x.denominator == 1 for x in a+b)
    a, b = tuple(map(int, a)), tuple(map(int, b))
    c = divide(a, (b[0], -b[1]))
    assert all(x.denominator == 1 for x in c)
    c = tuple(map(int, c))
    assert norm(c) == target
    if c[0] < 0:
        c = tuple(-x for x in c)
    return c


def gaussian_mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def gaussian_norm(a):
    return a[0]*a[0]+a[1]*a[1]


def gaussian_gcd(a, b):
    while b != (0, 0):
        den = gaussian_norm(b)
        numer = gaussian_mul(a, (b[0], -b[1]))
        q = tuple(nearest(F(x, den)) for x in numer)
        qb = gaussian_mul(q, b)
        r = tuple(x-y for x, y in zip(a, qb))
        assert gaussian_norm(r) < den
        a, b = b, r
    return a


def real_to_gaussian(A, theta):
    W = norm(theta)
    assert W > 0 and W % 2 and W % 11
    assert A*A+44 == 25*W
    content = gcd(*theta)
    u, v = (z//content for z in theta)
    w = W//(content*content)
    assert u*u-11*v*v == w and gcd(u, v) == 1
    if w == 1:
        result = (content, 0)
    else:
        assert gcd(22*v, w) == 1
        r = A*u*pow(22*v, -1, w) % w
        assert (r*r+1) % w == 0
        out = gaussian_gcd((w, 0), (r, 1))
        assert gaussian_norm(out) == w
        result = tuple(content*z for z in out)
    assert gaussian_norm(result) == W
    return result


def gaussian_to_real(A, pair):
    W = gaussian_norm(pair)
    assert W > 0 and W % 2 and W % 11
    assert A*A+44 == 25*W
    content = gcd(*pair)
    u, v = (z//content for z in pair)
    w = W//(content*content)
    assert u*u+v*v == w and gcd(u, v) == 1
    if w == 1:
        return (content, 0)
    assert gcd(2*v, w) == 1
    r = A*u*pow(2*v, -1, w) % w
    assert (r*r-11) % w == 0
    out, _, _ = egcd((w, 0), (r, 1))
    assert norm(out) == w
    if out[0] < 0:
        out = tuple(-x for x in out)
    result = tuple(content*z for z in out)
    assert norm(result) == W and result[0] > 0
    return result


def cofactor_to_original(Z, C, alpha, denominator):
    A = 50*Z*Z+9
    W = 100*Z**4+36*Z*Z+5
    V, rem = divmod(W, 1621*C*C)
    assert rem == 0 and norm(alpha) == denominator*denominator*V
    theta = integralize(alpha, denominator)
    lifted = mul((C, 0), mul((64, 15), theta))
    assert norm(lifted) == W
    gaussian = real_to_gaussian(A, lifted)
    original = gaussian_mul((1, 2), gaussian)
    assert gaussian_norm(original) == 500*Z**4+180*Z*Z+25
    return theta, gaussian, original


def chi(theta):
    x, y = theta
    assert norm(theta) % 2
    return x*(-1 if y % 2 else 1) % 11


def orientation_replay():
    # Cover all three parity branches in the proof at a small genuine W(Z).
    controls = [(4, 1), (7, 2), (2713, 818)]
    branches = set()
    for x, y in controls:
        Z, A, W = 0, 9, 5
        assert norm((x, y)) == W and x > 0
        B = 5*x
        assert B > A and (B-A)*(B+A) == 11*(25*y*y+4)
        if y % 2:
            assert x % 4 == 0 and (B-A) % 4 == 3 and (B+A) % 4 == 1
            assert (B-A) % 11 == 0
            branches.add('odd_y')
        else:
            h = y//2
            assert h % 2 and x % 8 in (1, 7)
            U, J = (B-A)//2, (B+A)//2
            assert U*J == 11*(25*h*h+1) and J % 11 == 0
            if x % 8 == 1:
                assert (U % 4, J % 4) == (2, 3)
                branches.add('even_y_x1')
            else:
                assert (U % 4, J % 4) == (1, 2)
                branches.add('even_y_x7')
        assert 5*chi((x, y)) % 11 == (-A) % 11
        # Dropping total positivity flips the required direction.
        assert 5*chi((-x, -y)) % 11 != (-A) % 11
    assert branches == {'odd_y', 'even_y_x1', 'even_y_x7'}
    # A true polynomial integer control showing that even Z is necessary.
    Z, theta = 5, (252, -3)
    A, W = 50*Z*Z+9, 100*Z**4+36*Z*Z+5
    assert norm(theta) == W == 66**2+243**2
    assert chi(theta) == 1 and -A*pow(5, -1, 11) % 11 == 10
    odd_branches = set()
    for x, y in [(252, -3), (2421, 726), (2619, 786)]:
        assert norm((x, y)) == W and x > 0
        B = 5*x
        assert B > A and (B-A)*(B+A) == 11*(25*y*y+4)
        if y % 2:
            assert x % 4 == 0 and (B-A) % 4 == 1 and (B+A) % 4 == 3
            assert (B+A) % 11 == 0
            odd_branches.add('odd_y')
        else:
            h = y//2
            assert h % 2 and x % 8 in (3, 5)
            U, J = (B-A)//2, (B+A)//2
            assert U*J == 11*(25*h*h+1) and U % 11 == 0
            if x % 8 == 3:
                assert (U % 4, J % 4) == (2, 1)
                odd_branches.add('even_y_x3')
            else:
                assert (U % 4, J % 4) == (3, 2)
                odd_branches.add('even_y_x5')
        assert 5*chi((x, y)) % 11 == A % 11
        assert 5*chi((-x, -y)) % 11 != A % 11
    assert odd_branches == {'odd_y', 'even_y_x3', 'even_y_x5'}
    C = 10079*1439*90227
    assert C % 11 == 3 and chi((64, 15)) == 2
    assert (-9*pow(5, -1, 11)*pow(C*chi((64, 15)), -1, 11)) % 11 == 3
    assert (-9*pow(5, -1, 11)*pow(5*chi((64, 15)), -1, 11)) % 11 == 4
    for a in controls:
        for b in controls:
            assert chi(mul(a, b)) == chi(a)*chi(b) % 11
    print('PASS: automatic orientation for both Z parities, all six cases and sign controls')


if __name__ == '__main__':
    verify_box_certificate()
    assert 39**2+10**2 == 64**2-11*15**2 == 1621
    W11 = 100*2**4+36*2**2+5
    assert W11 % 121 == 55 and W11//11 % 11 == (2*pow(5, -1, 11))**2 % 11
    assert pow((-W11//11) % 11, 5, 11) == 10
    orientation_replay()
    rational_control = (-342, -101)
    assert norm(rational_control) == 49*97
    assert norm(integralize(rational_control, 7)) == 97
    Z = 12
    A = 50*Z*Z+9
    known = (1390, 383)
    theta = gaussian_to_real(A, known)
    assert norm(theta) == gaussian_norm(known)
    scaled = mul(theta, (-15, -4))
    assert norm(scaled) == 49*norm(theta)
    integer = integralize(scaled, 7)
    recovered = real_to_gaussian(A, integer)
    assert gaussian_norm(recovered) == gaussian_norm(known)
    print('AUXILIARY Z=12: Gaussian -> real -> denominator7 -> real -> Gaussian',
          known, theta, integer, recovered)
    Z = 1008
    cofactor = (363830, 79019)
    alpha = mul(cofactor, (-15, -4))
    result = cofactor_to_original(Z, 1, alpha, 7)
    print('AUXILIARY Z=1008: factor-free true cofactor -> original +25', result)
    print('PASS: no factorization, no six-allocation orientation assumption; no new frozen witness')
