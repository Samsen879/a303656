from fractions import Fraction as F
from math import gcd, isqrt

X, A, q, S, D, r1 = 2**74, 557, 1087, 460781, 121, 727
s, t, ell, u, r2 = 3206, 62174, 88873, 72944195647, 96834691951
C, R, h = A*q, S*D*r1, (s-t)//9
p, n = ell*u, s + 9*C*ell*u
assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
assert R*r2-C*ell*u == h and n-t == 9*R*r2
assert p % 168 == 127 and r2 % 4 == 3
assert gcd(ell, 168*C*R*h) == 1
assert X**222 <= ell**1000 <= X**225
assert all(a > 1 and all(a % d for d in range(2, isqrt(a)+1))
           for a in (ell, r2))
assert all(u % d for d in range(2, 11))
assert F(2475,392) < F(3,4)*F(466,55)
print(n, ell, u, r2)
