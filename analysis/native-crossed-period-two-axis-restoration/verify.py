from itertools import product
from math import gcd, isqrt, prod

P = (379, 271, 1567, 163, 811)
M = 216 * prod((7, 19, 31, 11, 71))
a, L = 644012603, 2940465204810
assert all(p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
           for p in P)
assert L % 630 == L % 90 == 0

def order(b, p):
    z, k = b % p, 1
    while z != 1:
        z, k = z*b % p, k+1
    return k

def shift(x, y, q):
    return (pow(3, 10+L*x, q) + pow(5, 8+L*y, q)) % q

assert gcd(a-shift(0, 0, M), M) == 1
assert (a-shift(0, 0, M)) % 4 == 1
assert [tuple(order(pow(b, L, p), p) for b in (3, 5)) for p in P] == [
    (3, 1), (1, 3), (3, 3), (9, 3), (9, 9)]

grid = list(product(range(9), repeat=2))
menus = []
for p in P:
    masks = {}
    for i, (x, y) in enumerate(grid):
        r = shift(x, y, p)
        masks[r] = masks.get(r, 0) | (1 << i)
    menus.append(masks)
assert list(map(len, menus)) == [3, 3, 9, 27, 72]
assert max((b0 | b1 | b2 | b3 | b4).bit_count()
           for b0, b1, b2, b3, b4 in product(*(row.values() for row in menus))) == 59
worst = (180, 188, 1422, 66, 328)
assert sum(all(shift(x, y, p) != r for p, r in zip(P, worst))
           for x, y in grid) == 22

# One common address blocks both anchored one-axis routes at valuation one.
bad, modulus = a, M
for p in P[:2]:
    q = p*p
    bad += modulus * ((shift(0, 0, q)+p-bad)*pow(modulus, -1, q) % q)
    modulus *= q
assert tuple(order(pow(b, L, 379**2), 379**2) for b in (3, 5)) == (3, 1)
assert tuple(order(pow(b, L, 271**2), 271**2) for b in (3, 5)) == (1, 3)
assert all((bad-shift(0, y, 379**2)) % 379**2 == 379 for y in range(9))
assert all((bad-shift(x, 0, 271**2)) % 271**2 == 271 for x in range(9))

# Separate literal positive norm control on the original address.
n = 1339546211
w = n - 3**10 - 5**8
assert n % M == a and w == 1036**2 + 36579**2
assert gcd(w, M * prod(P)) == 1