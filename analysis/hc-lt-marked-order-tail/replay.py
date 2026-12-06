from fractions import Fraction as F
from math import lcm

p = 7
T = lcm(*(next(k for k in range(1, 295) if pow(a, k, 343) == 1)
          for a in (3, 5)))

def pair_kernel(k, h):
    q = p**k
    a = []
    for x in range(q):
        if x == 0:
            a.append(F(1) if k % 2 == 0 else F(1, p))
            continue
        v = 0
        while x % p == 0:
            x //= p
            v += 1
        a.append(1 + F(1, p) if v % 2 == 0 else F(0))
    return sum(a[x]*a[(x+h) % q] for x in range(q))/q

print(T, [str(pair_kernel(1, h)) for h in (1, 7, 49)],
         [str(pair_kernel(4, h)) for h in (1, 7, 49)])
for r, d in ((10, 1), (14, 0)):
    h = 3 + 5**d
    neg, pos = (next(n for n in range(r, 24*343, 24)
                     if (n-h) % 343 == u) for u in (7, 49))
    assert all(pow(a, T, 343) == 1 for a in (3, 5))
    assert neg % 7 == pos % 7 == h % 7
    print(r, h, neg, pos)
