from collections import Counter
from fractions import Fraction
from math import gcd, prod

L, n = 2940465204810, 1339546211
s0 = 3**10 + 5**8
old = (7, 19, 31, 11, 71)
first = (379, 271, 1567, 163, 811)
pairs = ((431, 43), (827, 59), (2287, 127))
M0 = 216 * prod(old)
assert n % M0 == 644012603 and n-s0 == 1036**2 + 36579**2
assert gcd(n-s0, M0 * prod(first) * prod(p for p, q in pairs)) == 1
assert all(pow(b, 9*L, p) == 1 for p in first for b in (3, 5))

P = Fraction(1)
expected = ({42:4, 43:39}, {58:5, 59:54}, {126:7, 127:120})
for (p, q), histogram in zip(pairs, expected):
    for b in (3, 5):
        assert pow(b, L, p) != 1 and pow(b, q*L, p) == 1
        z = pow(b, L, q*q)
        assert z % q == 1 and z != 1
    buckets = [0] * q
    for x in range(q):
        for y in range(q):
            c, d = 10+L*x, 8+L*y
            if (pow(3,c,p) + pow(5,d,p) - n) % p:
                digit = (pow(3,c,q*q) + pow(5,d,q*q) - s0) % (q*q)
                assert digit % q == 0
                buckets[digit//q] += 1
    assert dict(Counter(buckets)) == histogram
    k = sum(buckets)
    closed = (1 + Fraction(q-1, q*q)
          + (sum(Fraction(t*t, k*k) for t in buckets)
             - Fraction(1,q)) / (q*q))
    weights = [Fraction(buckets[(r-s0)%(q*q)//q],k)
               if (r-s0)%q==0 else 1+Fraction(1,q) for r in range(q*q)]
    assert sum(weights) == q*q
    assert sum(t*t for t in weights)/(q*q)==closed
    P *= closed
assert P-1 == Fraction(
    4323174453243645796742668742119343,
    90295787251603282549463042762501640)