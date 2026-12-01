from fractions import Fraction as F
from math import gcd, prod

s = 8
Q, b = 216*7**3, s+7**2
ps = (11,19,23)
assert gcd(Q, prod(ps)) == 1

X = Q*prod(ps)
ns = range(X+b, 2*X+1, Q)
assert len(ns) == prod(ps)
assert all((n-s) % 7**3 == 49 and (n-s) % 3 == 1 for n in ns)

small = [n for n in ns if (n-s) % 11]
escape = [n for n in small if all((n-s) % p for p in ps[1:])]
R = [sum((n-s) % p == 0 for p in ps[1:]) for n in small]

assert len(small) == 4370 and len(escape) == 3960
assert F(sum(R), len(R)) == F(1,19)+F(1,23)
assert F(sum(j*(j-1) for j in R), len(R)) == F(2,19*23)

