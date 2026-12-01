from math import gcd, isqrt

W, a, s, t = 695533608, 644012603, 449674, 922066
X, u, r, p = 10**15, 1999, 25, 44739835559401
N = t + r*p
factors = (2, 3, 5, 56993, 1308343)
assert all(all(q % d for d in range(2, isqrt(q)+1))
           for q in factors + (u,))
assert p-1 == 2**3 * 3 * 5**2 * 56993 * 1308343
assert pow(7,p-1,p) == 1
assert all(gcd(pow(7,(p-1)//q,p)-1,p) == 1 for q in factors)
assert (N % W, (N-s) % u, u % 4, p % 4) == (a, 0, 3, 1)
assert X < N <= 2*X
assert X**220 < u**1000 <= X**221
assert X**910 < p**1000 <= X**911
assert (N-1-t) < r*p <= (N-t)
assert not (N-t < r*p <= N+1-t)
