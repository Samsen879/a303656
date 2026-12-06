from itertools import combinations
from math import isqrt, prod

X, A, q, s, t = 2**48, 557, 1087, 3206, 62174
for p, factors, expected in [
    (88221127, (11, 787, 6170067613), [(8657, 6170067613, 1)]),
    (88224823, (5, 11, 180623, 5376997), [(180623, 295734835, -1)]),
]:
    n, m = s + 9*A*q*p, prod(factors)
    assert X < n <= 2*X and n-t == 9*m
    assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
    assert X**51 <= p**100 <= X**58 and X <= q**1000
    assert (p*q)**100000 <= X**99999
    assert A % 4 == 1 and p % 4 == q % 4 == 3
    assert all(r > 1 and all(r % d for d in range(2, isqrt(r)+1))
               for r in (A, q, p, *factors))
    inert = [r for r in factors if r % 4 == 3]
    got = []
    for k in range(len(inert)+1):
        for subset in combinations(inert, k):
            d = prod(subset)
            e = m//d
            if d**25 > X**6 and (9*e)**5 >= X**3 > (9*e)**4:
                got.append((d, e, (-1)**k))
    assert got == expected
    print(got)

