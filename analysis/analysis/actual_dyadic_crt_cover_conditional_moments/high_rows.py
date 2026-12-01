from itertools import product
from math import isqrt

def row(n, p, box):
    assert p % 4 == 3
    assert all(p % d for d in range(2, isqrt(p)+1))
    return [(c, d) for c, d in box
            if (n-3**c-5**d) % (p*p) in range(p, p*p, p)]

def det(points):
    (x,y), (u,v), (s,t) = [(3**c,5**d) for c,d in points]
    return (u-x)*(t-y)-(s-x)*(v-y)

low = [(0,3), (1,2), (2,1)]
assert row(147, 7, low) == low
assert det(low) == 560

box = list(product(range(3,5), range(5,7)))
assert max(3**c+5**d for c,d in box) < 16160
assert 127 > 3*15
assert row(16160, 127, box) == [(3,6), (4,5)]
