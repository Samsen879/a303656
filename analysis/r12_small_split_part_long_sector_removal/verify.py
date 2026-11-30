from itertools import combinations
from math import isqrt, prod

X, K, A, q = 2**48, 2**26, 557, 1087
s, t, p, S = 3206, 62174, 88253383, 5
ps = (31, 59, 37507, 155783)
m, n = S*prod(ps), s + 9*A*q*p

assert X < n <= 2*X and n-t == 9*m
assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
assert A % 4 == S % 4 == 1 and p % 4 == q % 4 == 3
assert all(r % 4 == 3 for r in ps)
assert all(r > 1 and all(r % j for j in range(2, isqrt(r)+1))
           for r in (A, q, p, S, *ps))
assert X**501 <= p**1000 <= X**990 and X <= q**1000
assert (p*q)**100000 <= X**99999 and K*max(ps) <= m

R, belt = 0, []
for k in range(len(ps)+1):
    for factors in combinations(ps, k):
        d = prod(factors)
        sign = (-1)**k
        R += sign * (S*d < K)
        w = sign * (int(S*d < K) - int(K*d <= m))
        if w:
            belt.append((d, w))
assert R == 2 and sum(w for _, w in belt) == 2*R
print(R, belt)

