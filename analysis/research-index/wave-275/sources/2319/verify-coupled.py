from fractions import Fraction as Q
from math import gcd


def mul(z, w):
    x, y = z
    r, s = w
    return x*r-y*s, x*s+y*r


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def scale(k, z):
    return k*z[0], k*z[1]


a, d, t = Q(58, 17), Q(17, 29), Q(783, 17)
z, N = (8, 1), 65
for s, A, expected in [
    (Q(1060392, 29), 124752, (0, 0)),
    (Q(1088986, 29), 128116, (2228, 2846)),
]:
    assert (a*s, d*t, 2*a*d) == (A, 27, 4)
    assert gcd(A, N) == gcd(27, N) == 1
    x, y, j, k = N*a, t, N*d, s
    assert (x.denominator, y.denominator, j.denominator, k.denominator) == (17, 17, 29, 29)
    assert (x.numerator**2+y.numerator**2) % 17**2 == 0
    assert (j.numerator**2+k.numerator**2) % 29**2 == 0
    w = scale(Q(1, 2*N), mul(z, (s-x, t-j)))
    za, izd = scale(a, z), scale(d, (-1, 8))
    p = scale(2, mul(w, add(add(w, za), izd)))
    q = scale(2, mul(add(w, za), add(w, izd)))
    assert tuple(2*N*N*c % (2*N*N) for c in p) == expected
    assert tuple(2*N*N*c % (2*N*N) for c in q) == expected
    if expected == (0, 0):
        assert p == (9961574, 2556522) and q == (9961510, 2556774)
print("PASS: independent exact rational controls")
