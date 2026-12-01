from itertools import product
from math import gcd, prod

L = 2940465204810
P = (379, 271, 1567, 163, 811, 431, 827, 2287)
T = 9 * 43 * 59 * 127
M0 = 216 * prod((7, 19, 31, 11, 71))
a, n = 644012603, 1339546211

def shift(x, y, q):
    return (pow(3, 10+L*x, q) + pow(5, 8+L*y, q)) % q

menus = []
for p in P[:5]:
    masks = {}
    for i, (x, y) in enumerate(product(range(9), repeat=2)):
        r = shift(x, y, p)
        masks[r] = masks.get(r, 0) | (1 << i)
    menus.append(tuple(masks.values()))
assert list(map(len, menus)) == [3, 3, 9, 27, 72]
assert max((a0 | a1 | a2 | a3 | a4).bit_count()
           for a0, a1, a2, a3, a4 in product(*menus)) == 59

for p, q in zip(P[5:], (43, 59, 127)):
    for b in (3, 5):
        v = pow(b, L, p)
        assert v != 1 and pow(v, q, p) == 1

assert n % M0 == a
s = 3**10 + 5**8
assert n-s == 1036**2 + 36579**2
assert gcd(n-s, M0 * prod(P)) == 1
assert all(shift(0, 0, p) == shift(T, 0, p) for p in P)
assert (shift(0, 0, 431**2), shift(T, 0, 431**2)) == (78152, 125131)
from fractions import Fraction
survival=Fraction(22,81)*Fraction(42,43)*Fraction(58,59)*Fraction(126,127)
assert survival>Fraction(129,500)
print("whole correlated fiber minimum fraction on the index torus",survival)
