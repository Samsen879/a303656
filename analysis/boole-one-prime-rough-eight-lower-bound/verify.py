from math import isqrt

X, A, q, S, D, r1 = 2**67, 557, 1087, 460781, 121, 727
s, t, j = 3206, 62174, 7
C, R, h = A*q, S*D*r1, (s-t)//9
p = 88838359 + 168*R*j
r2 = 1327 + 168*C*j
n = s + 9*C*p
a, b = 152111, 313373201

assert R*r2-C*p == h and n-t == 9*R*r2
assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
assert p % 168 == 127 and r2 % 4 == 3 and r1 < r2
assert p == a*b and a % 4 == 3 and b % 4 == 1
assert all(v > 1 and all(v % d for d in range(2, isqrt(v)+1))
           for v in (a, b, r2))
assert all(v**200 > X**23 and v*v < X for v in (a,b))
print(n, r2, p, a, b)
