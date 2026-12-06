from itertools import combinations
from math import isqrt, prod

X, D, s = 2**48, 2**24, 3**4 + 5**5
rows = [
    (353034621151067, 229, (431, 563, 727, 971),
     ((182,189),(190,197),(198,205),(206,213))),
    (308607949335107, 1289, (419, 63488879),
     ((180,220),(540,580))),
]
for n, a, ps, box in rows:
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
    assert n-s == 9*a*prod(ps) and a % 4 == 1
    assert all(p % 4 == 3 for p in ps)
    assert all(all(p % d for d in range(2, isqrt(p)+1))
               for p in (a, *ps))
    assert all(X**lo <= p**1000 <= X**hi
               for p, (lo, hi) in zip(ps, box))
    hits = [[prod(v) for v in combinations(ps, k) if prod(v) <= D]
            for k in range(len(ps)+1)]
    if len(ps) == 4:
        assert list(map(len, hits)) == [1, 4, 6, 0, 0]
        assert prod(ps)**4 > X**3
    else:
        assert hits == [[1], [ps[0]], []]
    print(n, list(map(len, hits)))
