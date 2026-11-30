from itertools import combinations
from math import isqrt, prod

X, K, A, q, s, t = 2**48, 2**26, 557, 1087, 3206, 62174
for p, factors, expected in [
    (88196263, (5, 1008947, 10585139), -1),
    (88198783, (5, 23, 61, 7612365923), 0),
]:
    n, m = s + 9*A*q*p, prod(factors)
    assert X < n <= 2*X and n-t == 9*m
    assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
    assert A % 4 == 1 and p % 4 == q % 4 == 3
    assert all(r > 1 and all(r % j for j in range(2, isqrt(r)+1))
               for r in (A, q, p, *factors))
    assert X**501 <= p**1000 <= X**990 and X <= q**1000
    assert (p*q)**100000 <= X**99999
    inert = [r for r in factors if r % 4 == 3]
    ell = max(inert)
    assert K*ell > m
    value = sum((-1)**k for k in range(len(inert)+1)
                for ds in combinations(inert, k) if m//prod(ds) < K)
    assert value == expected
    print(n, ell, value)

