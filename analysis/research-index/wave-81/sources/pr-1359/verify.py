from itertools import combinations
from math import isqrt, prod

X, A, q, s, t = 2**48, 557, 1087, 3206, 62174
for p, factors, expected in [
    (88202479, (67, 3571, 223203437), [(3571, 14954630279, -1)]),
    (88256071, (19, 167, 1187, 14187587), [(3173, 16840665769, 1)]),
]:
    n = s + 9*A*q*p
    m = prod(factors)
    assert n-t == 9*m and X < n <= 2*X
    assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
    assert A % 4 == 1 and p % 4 == q % 4 == 3
    assert all(r > 1 and all(r % d for d in range(2, isqrt(r)+1))
               for r in (A, q, p, *factors))
    assert X**501 <= p**1000 <= X**990 and q**1000 >= X
    assert (p*q)**100000 <= X**99999
    inert = [r for r in factors if r % 4 == 3]
    got = []
    for k in range(len(inert)+1):
        for subset in combinations(inert, k):
            d = prod(subset)
            e = m//d
            if d**25 > X**6 and (9*e)**4 >= X**3:
                got.append((d, e, (-1)**k))
    assert got == expected
    print(got)

