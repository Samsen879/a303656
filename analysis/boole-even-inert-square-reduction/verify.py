from math import isqrt, prod

X, K, A, q, s, t = 2**48, 2**26, 557, 1087, 3206, 62174
D = 121
for p, split, rough, expected in [
    (87882943, (5, 89), (23687, 41719), (-1, 1)),
    (88838359, (29, 15889), (727, 1327), (1, 1)),
]:
    S = prod(split)
    J = prod(rough)
    m, n = S*D*J, s + 9*A*q*p
    assert X < n <= 2*X and n-t == 9*m
    assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
    assert X**501 <= p**1000 <= X**990 and q**1000 >= X
    assert (p*q)**100000 <= X**99999
    assert all(r > 1 and all(r % j for j in range(2, isqrt(r)+1))
               for r in (A, q, p, 11, *split, *rough))
    assert all(r % 4 == 1 for r in (A, *split))
    assert all(r % 4 == 3 for r in (q, p, *rough))
    assert 11 < 64 < min(rough) and S < K and K*max(rough) <= m

    divisors = [(1, 1), (rough[0], -1), (rough[1], -1), (J, 1)]
    R = sum(v*w for a, v in ((1, 1), (11, -1), (121, 1))
                  for d, w in divisors if S*a*d < K)
    reduced = sum(w for d, w in divisors if S*D*d < K)
    assert (R, reduced) == expected
    print(n, m//D, R, reduced)
