from math import gcd, isqrt

A, q, s, t, D, r1 = 557, 1087, 3206, 62174, 121, 727
C, h = A*q, (s-t)//9
for X, split, p, r2, expected in [
    (2**48, (29, 15889), 88838359, 1327, 1),
    (2**68, (13, 15889), 54711957598831, 1823086583, 13),
]:
    R = split[0]*split[1]*D*r1
    n = s + 9*C*p
    assert R*r2 - C*p == h and gcd(C, R) == 1
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
    assert p % 168 == 127 and r2 % 4 == 3
    assert X**501 <= p**1000 <= X**990
    assert X <= q**1000 and (p*q)**100000 <= X**99999
    assert r1 < r2 and r2*isqrt(X) <= R*r2
    nu = sum((p+168*R*j) % 13 == 0 or
             (r2+168*C*j) % 13 == 0 for j in range(13))
    assert nu == expected
    if nu == 1:
        assert all(v > 1 and all(v % d for d in range(2, isqrt(v)+1))
                   for v in (A, q, 11, *split, r1, r2, p))
    else:
        assert p > 13 and p % 13 == 0
    print(n, nu)
