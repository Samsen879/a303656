from math import gcd
from fractions import Fraction as F

X, N = 77195976023056, 101595151532339
W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8
u, v = 44521297, 46714903
r, a0, j = 45943, 43891, 42532796

assert X < N <= 2*X and N % W == a
assert (N-s) % u == (N-t) % v == 0
assert X**550 < u**1000 <= X**551 and X**552 < v**1000 <= X**553
assert r*j-a0*u == gcd(j,u) == gcd(a0,r) == 1
assert u**1000 > X**481 and r**1000 <= X**340
assert min(j,u-j)**1000 > X**340
z = W*j % u
assert X < 2**10000 and min(z,u-z)**1000 > X**300
assert F(j,u)-F(a0,r) == F(1,r*u)
print('PASS: physical native fixture in the new rational-center primitive slice')
