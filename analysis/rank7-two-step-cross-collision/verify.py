from itertools import combinations
from math import gcd, lcm

E = ((0, 1, 0), (0, 0, 1))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def scale(k, a):
    return tuple(k*x for x in a)

def Q(h, a):
    # Q_h = 3 R_h.
    return tuple(3*x-2*dot(h, a)*y for x, y in zip(a, h))

def frame(h, k):
    # Pull back the six measurements, clearing denominator 9.
    return ([scale(9, e) for e in E] +
            [scale(3, Q(h, e)) for e in E] +
            [Q(h, Q(k, e)) for e in E])

def lines(F):
    out, contents = set(), set()
    for a, b in combinations(F, 2):
        for s in (-1, 1):
            r = tuple(x+s*y for x, y in zip(a, b))
            d = gcd(*r)
            if d:
                contents.add(d)
                sign = 1 if next(x for x in r if x) > 0 else -1
                out.add(tuple(sign*x//d for x in r))
    return sorted(out), contents

def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2]
                 for i in range(3))

def bound(a, b):
    w = cross(a, b)
    d = gcd(*w)
    assert d
    return dot(w, w)//d

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 48 == 17
h = (1, 1, 1)
all_bounds, all_contents = set(), set()
for k, count in (((1, 1, -1), 23), ((1, -1, -1), 21)):
    S, contents = lines(frame(h, k))
    assert len(S) == count
    all_contents.update(contents)
    all_bounds.update(bound(a, b) for a, b in combinations(S, 2))
P = lcm(*all_bounds, *all_contents)
assert len(all_bounds) == 122
assert P == 140209145800469133920739896343227773200
assert gcd(C, 9*P) == 1
print("literal", (23, 21), len(all_bounds), gcd(C, 9*P))

def turn(h, v):
    w = Q(h, v)
    assert all(x % 3 == 0 for x in w)
    return tuple(x//3 for x in w)

def sat(D, n):
    return gcd(D, pow(n, D.bit_length(), D))

k = (1, 1, -1)
a, b = (1, -2, 1), (1, 1, -5)
assert cross(a, b) == (9, 6, 3) and bound(a, b) == 42
S, _ = lines(frame(h, k))
assert a in S and b in S

for v, D, expected in (((5, 22, 18), 833, 49),
                       ((19, -6, -10), 497, 7)):
    assert dot(v, v) == D and gcd(*v) == 1 and D % 48 == 17
    v1 = turn(h, v)
    v2 = turn(k, v1)
    for x, y, z in (v, v1, v2):
        assert gcd(x, y) == gcd(x, z) == gcd(D, y*z) == 1
    A, B = dot(a, v), dot(b, v)
    assert 3*(v[1]+v1[1]) == -2*A
    assert 9*(v1[1]-v2[1]) == 2*B
    assert gcd(D, A, B) == 7
    assert gcd(sat(D, A), sat(D, B)) == expected
    print(D, A, B, expected)

assert 833 == 7**2+28**2 and 833 % 343 == 147
assert 497 == 7*71 and 497 % 49 == 7
