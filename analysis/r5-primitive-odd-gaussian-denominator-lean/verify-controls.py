from fractions import Fraction as Q
from math import gcd


def mul(z, w):
    x, y = z
    a, b = w
    return x*a-y*b, x*b+y*a


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def sc(k, z):
    return k*z[0], k*z[1]


def outputs(z, a, s, d, t):
    u, v = z
    norm = u*u+v*v
    w = sc(Q(1, 2*norm), mul(z, (s-norm*a, t-norm*d)))
    za, izd = sc(a, z), sc(d, (-v, u))
    return w, sc(2, mul(w, add(add(w, za), izd))), sc(2, mul(add(w, za), add(w, izd)))


assert outputs((8, 1), 2, 164, 1, 77) == ((2, 1), (46, 78), (-18, 330))
assert outputs((8, 1), Q(2, 5), 60, 5, 337) == ((2, 1), (-82, 166), (-146, 418))
assert outputs((8, 1), Q(2, 17), 34, 17, Q(18469, 17)) == (
    (Q(30, 17), Q(-16, 17)), (204, 504), (140, 756),
)
assert outputs((3, 0), Q(2, 3), 6, 1, 15) == ((0, 1), (-8, 4), (-8, 16))
assert outputs((8, 1), 2, 139, 1, 72) == ((Q(1, 2), Q(1, 2)), (5, 26), (-59, 278))
assert gcd(gcd(65, 5), 60) == 5
assert gcd(65, 18469) == 1
print("PASS: independent rational Gaussian controls")
