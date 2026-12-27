# python3 -I -B -S code/rect_orbits.py
from fractions import Fraction as Q
from math import gcd, isqrt
from itertools import product
from collections import Counter
from runpy import run_path

phi = run_path("code/row_jets.py")["phi"]
stat = Counter()


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def norm(a):
    return a[0]**2 + a[1]**2


def small(d, s):
    z = isqrt(2*d)
    p = [(i, j) for i in range(z+1) for j in range(-z, z+1)
         if (i or j) and (s*i+j) % d == 0]
    v = min(p, key=norm)
    t = (s*v[0]+v[1])//d
    assert norm(v) <= 2*d and gcd(v[0], t) == 1
    # Coordinates in the basis (1,-s), (0,d).
    h = next(i for i in range(max(1, v[0])) if (1+t*i) % v[0] == 0)
    w = (h, (1+t*h)//v[0]*d-s*h)
    b = round(Q(w[0]*v[0]+w[1]*v[1], norm(v)))
    w = (w[0]-b*v[0], w[1]-b*v[1])
    assert det(v, w) == d and (s*w[0]+w[1]) % d == 0
    assert norm(w)*norm(v) <= d*d + Q(norm(v)**2, 4)
    return v, w


def test(d, s):
    v, w = small(d, s)
    a, b = norm(v), norm(w)

    def near(z):
        i, j = round(det(z, w)/Q(d)), round(det(v, z)/Q(d))
        x = (v[0]*i+w[0]*j, v[1]*i+w[1]*j)
        e = (z[0]-x[0], z[1]-x[1])
        t = 4*norm(e)-a-b
        assert t <= 0 or t*t <= 4*a*b
        return x, e

    # Slightly enlarge the centres of the four balls for exact rational inputs.
    t = 10**6
    h = Q(isqrt(a*t*t)+isqrt(b*t*t)+2, t)
    for i, j in product((-1, 1), repeat=2):
        (u, z), e = near((i*h, j*h))
        assert i*u > 0 and j*z > 0 and (s*u+z) % d == 0
        assert norm(e) <= h*h/4
        assert max(abs(u), abs(z))**2 <= 4*(a+b) + 8*isqrt(a*b)
        stat["corners"] += 1
    cuts = {}
    for p in [3, 5]:
        if d % p == 0:
            x, (u, z) = near((0, d//p))
            assert (s*u+z-d//p) % d == 0
            cuts[p] = u, z
    for r in range(d):
        y = (s*r % d, r)
        assert all((i*y[0]+j*y[1]) % d == 0 for i, j in (v, w))
        keep = all(d//gcd(i*y[0]+j*y[1], d) == p for p, (i, j) in cuts.items())
        assert keep == (gcd(r, d) == 1)
        stat["cyclic_points"] += 1
    for t in range(d):
        if s != t and gcd(t, d) == 1:
            assert any((i*t+j) % d != 0 for i, j in (v, w))
            stat["separation"] += 1
    stat["bases"] += 1


for d in [3, 5, 9, 15, 25, 27, 45, 75, 81, 125, 135, 225, 243]:
    assert sum(map(abs, phi(d))) <= 7
    for s in range(d):
        if gcd(s, d) == 1:
            test(d, s)
print(sorted(stat.items()))
