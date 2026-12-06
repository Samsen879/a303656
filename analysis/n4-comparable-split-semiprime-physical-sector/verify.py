from math import gcd, isqrt

W, a, s, t = 695533608, 644012603, 449674, 922066
X = 10**21
u, b, p, q, r = 13804891, 23, 643290853, 1469741641, 83
v, N = b*p*q, t+r*b*p*q

def prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n)+1))

assert all(map(prime, (u, b, p, q)))
assert (u%4, b%4, p%4, q%4) == (3, 3, 1, 1)
assert b < p and 2*p < q <= 4*p
assert (v, N) == (21745841140355724779, 1804904814649526078723)
assert gcd(u*v, W) == gcd(u, v) == 1
assert (N%W, (N-s)%u, (N-t)%v) == (a, 0, 0)
assert X < N <= 2*X
for m, lo, hi in ((u,340,341), (b,50,70), (v,920,921)):
    assert X**lo < m**1000 <= X**hi
assert N-1-t < b*r*p*q <= N-t
assert not (N-t < b*r*p*q <= N+1-t)
