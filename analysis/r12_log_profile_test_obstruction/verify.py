from math import gcd, isqrt

X, D, s = 2**48, 2**24, 3**4 + 5**5
n0, x = 281475144486083, 5592407
n1, a, q, p = 480764180700155, 557, 1087, 88227679
for n in (n0, n1):
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2

assert n0-s == 9*(x*x+4) and gcd(x, 2) == 1
assert n1-s == 9*a*q*p
assert all(r > 1 and all(r % d for d in range(2, isqrt(r)+1))
           for r in (a, q, p))
assert a % 4 == 1 and q % 4 == p % 4 == 3
assert p > D and q**3 < D**2
print((n0-s)//9, (n1-s)//9)

