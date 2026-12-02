from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

def order(base, p):
    n = p - 1
    for d in range(2, isqrt(p - 1) + 1):
        if n % d == 0 and prime(d):
            while n % d == 0 and pow(base, n // d, p) == 1:
                n //= d
    if n > isqrt(p - 1):
        for d in range(2, isqrt(p - 1) + 1):
            while n % d == 0 and prime(d) and pow(base, n // d, p) == 1:
                n //= d
        remaining = p - 1
        for d in range(2, isqrt(p - 1) + 1):
            while remaining % d == 0:
                remaining //= d
        if remaining > 1 and n % remaining == 0:
            if pow(base, n // remaining, p) == 1:
                n //= remaining
    return n

old = [r for r in range(7, 35802, 4) if prime(r)]
assert len(old) == 1913 and prod(F(r, r-1) for r in old) < F(5, 2)
assert F(270760259111, 10**12) + F(19, 1000) < F(3, 10)
assert 4 * F(7, 20) < F(6, 5)**2

p, q, k = 81944351, 78939491, 40972175
assert all(prime(r) and 2**26 < r < 2**29 and r % 4 == 3 for r in (p, q))
assert [order(3, r) for r in (p, q)] == [24461, 2135]
assert [order(9, r) for r in (p, q)] == [24461, 2135]
assert [order(5**18, r) for r in (p, q)] == [k, 56791]
L = lcm(24461, 2135)
assert L == 856135 and gcd(24461, 2135) == 61
assert pow(9, L, p*q) == 1 and pow(9, 24461, q) != 1
assert 4*L + 4 < 99*290000000//100
assert 3*3600**2 < k
assert F(203071536740874548, 10**18) + F(3, 2**1200) < F(204, 1000)
assert F(75, 49*p*k) * F(204, 1000) < F(1, 10**16)

X = F(457, 4)
lengths = [next(u for u in range(20) if (4*b**u)**100 > X**99)
           for b in (3, 5)]
assert lengths == [4, 3] and int(2*X) - int(X) == 114
labels = [3**u + 5**v for u, v in product(*map(range, lengths))]
p, R = 7, (11, 19)
c = prod(F(r-1, r) for r in R)
den = len(labels)**2
total = 0
for ys in product(*map(range, R)):
    live = Counter(s % p for s in labels
                   if all(y != s % r for y, r in zip(ys, R)))
    total += sum(v*v for v in live.values())
parts = Counter()
for i, j in product(range(len(labels)), repeat=2):
    d = labels[i] - labels[j]
    if d % p == 0:
        kind = "diagonal" if i == j else "repeat" if d == 0 else "distinct"
        parts[kind] += (prod(F(r-2+(d % r == 0), r) for r in R)-c*c)/den
assert F(total, den*prod(R)) == F(225, 1672)
assert parts == {"diagonal": F(435, 43681), "repeat": F(145, 87362),
                 "distinct": -F(235, 349448)}
