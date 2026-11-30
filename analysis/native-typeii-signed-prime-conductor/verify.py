from math import gcd, isqrt, prod

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))

X, s, q, a, j = 10**11, 3 + 5**2 + 4, 13, 1, 108
assert s == 3**3 + 5**1
for u, v, x, y, d, rows in [
    (11, 9, 20, 23, 71*101, [(39971, 60091, 4687), (39047, 79939, 6091)]),
    (17, 7, 20, 27, 4597, [(39079, 61043, 5969), (40429, 72869, 7373)]),
]:
    t, m = 3**u + 5**v, x*x + y*y
    h, D = (t-s)//4, m*d
    assert 4*h == t-s and gcd(D, q*a) == 1
    ps = [p for l, r, e in rows for p in (l, r)]
    M = prod(ps)
    assert len(set(ps)) == 4 and all(map(prime, ps+[q]))
    assert gcd(q*h, M) == 1
    assert rows[1][2]-rows[0][2] == q*j
    roots = []
    for l, r, e in rows:
        K, P = l*r, d*e
        n = 4*q*a*K+s
        assert e < min(ps) and l < r and K % 4 == 1
        assert X**2 < P**3 and P**10 <= X**7
        assert D*e+h == q*a*K and n == 4*D*e+t
        assert X < n <= 2*X and n % 216 == 4
        assert (n-s) % 16 == (n-t) % 16 == 4
        assert all((n-z) % p for z in (s, t) for p in (5, 7))
        assert 8*q*a*K > 2*X-s
        for p in (l, r):
            root = (-h*pow(e, -1, p)) % p
            assert D % p == root
            assert M//gcd(M, M//p) == p
            roots.append(root)
    print(prod(1 if l % 4 == 1 else -1 for l, r, e in rows), M, roots)
