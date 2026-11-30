from itertools import combinations
from math import isqrt, prod

X, K, A, q, s, t = 2**48, 2**26, 557, 1087, 3206, 62174
for p, split, D, rs, expected in [
    (88838359, (29, 15889), 121, (727, 1327), 1),
    (88227679, (293,), 1, (431, 571, 727, 1019), -3),
]:
    S, J = prod(split), prod(rs)
    m, n = S*D*J, s + 9*A*q*p
    assert X < n <= 2*X and n-t == 9*m
    assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
    assert X**501 <= p**1000 <= X**990 and X <= q**1000
    assert (p*q)**100000 <= X**99999
    assert all(r > 1 and all(r % j for j in range(2, isqrt(r)+1))
               for r in (A, q, p, 11, *split, *rs))
    assert A % 4 == 1 and all(r % 4 == 1 for r in split)
    assert all(r % 4 == 3 for r in (p, q, *rs))
    assert m % 24 == 5 and S*D < K and K*max(rs) <= m
    assert K*K < m*S*D

    terms = [(prod(ds), (-1)**k) for k in range(len(rs)+1)
             for ds in combinations(rs, k)]
    short = sum(w for d, w in terms if S*D*d < K)
    long = sum(w for d, w in terms if K*d > m)
    assert short == long == expected
    print(n, len(rs), short)

bad_t = 3**5 + 5**5
assert bad_t % 7 != n % 7 and (n-bad_t) % 9 == 0
assert ((n-bad_t)//9) % 24 == 11
print(bad_t, ((n-bad_t)//9) % 4)
