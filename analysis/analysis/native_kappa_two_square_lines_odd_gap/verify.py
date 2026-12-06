from math import gcd

def factors(n):
    n = abs(n)
    p, out = 2, []
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

def inert_free(n):
    assert n != 0
    return all(p % 4 != 3 for p in factors(n))

s, t = 3**8+1, 3**10+5**18
h = t-s
assert (s,t) == (6562,3814697324674)
assert h%864 == 0 and h%27 == 0 and h%81 != 0

H, ell, j = h//4, 193, 216000
S = ell*ell+j*j
assert gcd(ell,j) == 1
for r, y0, expected in [
    (71, 54, 1412476744237228727),
    (179, 0, 1554500888515656467),
]:
    assert (H-j*y0)%216 == 0
    C = (H-j*y0)//216
    xp = C*pow(ell,-1,j)%j
    yp = (C-ell*xp)//j

    def point(k):
        return 216*(xp+j*k), y0+216*(yp-ell*k)

    x0,y1 = point(0)
    roots = {}
    for sign in (-1,1):
        for p in factors(H+sign*S):
            if p < 7 or p%4 != 3:
                continue
            if j%p:
                z = -(x0+sign*ell)*pow(216*j,-1,p)%p
            else:
                z = -(y1+sign*j)*pow(-216*ell,-1,p)%p
            x,y = point(z)
            if (x+sign*ell)%p == 0 and (y+sign*j)%p == 0:
                assert p not in roots
                roots[p] = z

    hits = []
    for k in range(25,31):
        x,y = point(k)
        a = (x+ell)**2+(y+j)**2
        b = (x-ell)**2+(y-j)**2
        n = s+a
        assert ell*x+j*y == H and a-b == h and a > 0 and b > 0
        assert n%216 == r and a%3 and b%3 and a%2 and b%2
        truth = (inert_free(gcd(x+ell,y+j))
                 and inert_free(gcd(x-ell,y-j)))
        assert truth == all(k%p != z for p,z in roots.items())
        if truth:
            hits.append(n)
    assert len(hits) == 4 and hits[0] == expected

assert pow(3,8,864)==513 and pow(3,16,864)==513
assert pow(5,8,864)==pow(5,80,864)==97 and pow(5,216,864)==1
assert all((r-178-1-y*y)%216==0 for r,y in ((71,54),(179,0)))
print("native positive-fraction phase controls and signed line roots passed")
