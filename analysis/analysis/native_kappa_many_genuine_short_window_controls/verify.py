from math import gcd, lcm

def kappa(n):
    assert n > 0
    p = 2
    while p*p <= n:
        if n % p == 0 and p % 4 == 3:
            return False
        while n % p == 0:
            n //= p
        p += 1
    return n % 4 != 3

H, ell, M = 27, 1, lcm(216, 7)
cases = [
    (71, 2*H, 2*H, 8, 2, 108, 81, 27, 16),
    (179, 4*H, 8*H, 0, 4, 56, 4, 46, 20),
]
for r, A0, B0, d, dc, j, y0, x0, expected in cases:
    s, t = H**2 + 5**d, H**2 * 3**dc + 5**d
    assert t-s == A0*A0+B0*B0 and gcd(ell,j) == 1
    hits, negatives = set(), set()
    for k in range(20):
        y = y0 + 108*k
        x = A0//2-j*y
        assert x % 108 == x0 and ell*x+j*y == A0//2
        a = x*x+y*y+ell*ell+j*j
        assert (x+ell)**2+(y+j)**2 == a+A0
        assert (x-ell)**2+(y-j)**2 == a-A0
        if not (kappa(a-A0) and kappa(a+A0)):
            continue
        n = s+a*a+B0*B0
        assert n % 216 == r and gcd(a,B0) == 1
        assert n-t == (a-A0)*(a+A0) > 0
        hits.add(n)

        am = a+(-2*a)%M
        nm = s+am*am+B0*B0
        assert nm % M == n % M and gcd(am,B0) == 1
        assert nm-t == (am-A0)*(am+A0) > 0
        assert (am-A0)%4 == (am+A0)%4 == 3
        assert gcd(am-A0,am+A0) == 1
        assert not kappa(am-A0) and not kappa(am+A0)
        negatives.add(nm)

    assert len(hits) == len(negatives) == expected
    print(r, s, t, len(hits), len(negatives))
