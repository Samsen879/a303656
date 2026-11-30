from itertools import combinations
from math import isqrt, prod

X, A, q, s, t = 2**48, 557, 1087, 3206, 62174
for p, fs, expected in [
    (88211047, (163, 283, 1103, 1049683), [(1049683, 50880287, -1)]),
    (88218103, (5, 5, 23, 877, 953, 111143), [(2556289, 20894525, 1)]),
]:
    n, m = s + 9*A*q*p, prod(fs)
    assert X < n <= 2*X and n-t == 9*m
    assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
    assert p % 4 == q % 4 == 3 and A % 4 == 1
    assert all(r > 1 and all(r % i for i in range(2, isqrt(r)+1))
               for r in (A, q, p, *fs))
    assert X**51 <= p**100 <= X**58 and X <= q**1000
    assert (p*q)**100000 <= X**99999
    inert = [r for r in fs if r % 4 == 3]
    got = []
    for k in range(len(inert)+1):
        for subset in combinations(inert, k):
            d = prod(subset)
            e = m//d
            if (9*e)**5 < X**3 and (9*e*p)**10 >= X**11:
                got.append((d, e, (-1)**k))
    assert got == expected
    print(got)

