from fractions import Fraction as F
from itertools import product

B = (7, 11, 19, 23, 31, 43)
orders = [next(j for j in range(1, p) if pow(9, j, p) == 1)
          for p in B]
u = 1 - sum(F(1, j) for j in orders)
print(orders, u, F(2, 3)*u)

for r in (10, 14):
    d0 = int(r == 10)
    rows = [tuple((pow(3, c, p)+pow(5, d, p)) % p for p in (7, 11))
            for c, d in product(range(1, 30, 2), range(d0, 30, 2))]
    print(r, len(rows), min(sum(a != x and b != y for a, b in rows)
                            for x, y in product(range(7), range(11))))

def beta(k, x, p):
    x %= p**k
    if x == 0:
        return F(1) if k % 2 == 0 else F(1, p)
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return 1 + F(1, p) if v % 2 == 0 else F(0)

p = 7
for k in (1, 2, 3):
    m = p**k
    a = [beta(k, x, p) for x in range(m)]
    assert sum(a) == m
    if k > 1:
        assert all(sum(a[i::(m//p)])/p == beta(k-1, i, p)
                   for i in range(m//p))
    print(k, *[sum(a[x]*a[(x+h) % m] for x in range(m))/m
               for h in (1, 7, 49)])
