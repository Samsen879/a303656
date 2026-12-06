from math import isqrt, prod

X, D, A, q, s, t = 2**48, 2936, 557, 1087, 3206, 62174
assert D**25 <= X**6 < (D+1)**25
for p, f, hit in [
    (88223983, (5, 7237, 1476191917), True),
    (88196263, (5, 1008947, 10585139), False),
]:
    n = s + 9*A*q*p
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
    assert p % 168 == 127 and n-t == 9*prod(f)
    assert all(r > 1 and all(r % d for d in range(2, isqrt(r)+1))
               for r in (A, q, p, *f))
    assert X**501 <= p**1000 <= X**990 and q**1000 >= X
    assert (p*q)**100000 <= X**99999
    assert all(r > D for r in f if r % 4 == 3)
    assert all(r % 4 == 1 for r in f) == hit
    print(n, prod(f), hit)

