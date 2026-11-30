from itertools import combinations
from math import isqrt, prod

X, K, A, q, s, t = 2**48, 2**26, 557, 1087, 3206, 62174
for p, split, inert, expected in [
    (88144183, (5, 1216961), (1499, 5851), 1),
    (88227679, (293,), (431, 571, 727, 1019), -3),
]:
    S = prod(split)
    m, n = S*prod(inert), s + 9*A*q*p
    assert n-t == 9*m and X < n <= 2*X
    assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
    assert X**501 <= p**1000 <= X**990 and X <= q**1000
    assert (p*q)**100000 <= X**99999
    assert p % 4 == q % 4 == 3 and A % 4 == 1
    assert all(r % 4 == 1 for r in split)
    assert all(r % 4 == 3 for r in inert)
    assert all(r > 1 and all(r % d for d in range(2, isqrt(r)+1))
               for r in (p, A, q, *split, *inert))
    assert 100 <= S < K and K*max(inert) <= m
    value = sum((-1)**k for k in range(len(inert)+1)
                for ds in combinations(inert, k) if S*prod(ds) < K)
    assert value == expected
    print(n, S, value)
