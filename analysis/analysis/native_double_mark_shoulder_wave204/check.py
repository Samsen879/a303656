from math import gcd, isqrt

def prime(p):
    return p > 1 and all(p % a for a in range(2, isqrt(p)+1))

def inert_square_root(n):
    d, a = 1, 3
    assert n % 2
    while a*a <= n:
        e = 0
        while n % a == 0:
            n //= a
            e += 1
        if a % 4 == 3:
            assert e % 2 == 0
            d *= a**(e//2)
        a += 2
    assert n % 4 != 3
    return d

s,t = 3**10+5**4, 3**8+5**8
assert s % 343 == t % 343 == 335
h = (t-s)//49
X,z = 49*10**8,10**4
assert h == 6888 < z

for r,n,p,u,q,v,g,d in [
    (71,3012020927,13477,4561,11321,5429,1,1),
    (71,3441583151,11497,6109,11813,5945,41,1),
    (179,3000277979,10369,5905,16073,3809,1,1),
    (179,3519042155,19681,3649,17341,4141,41,1),
    (71,3356159687,11117,6161,14593,4693,1,19),
]:
    assert 3*X//5 < n <= 4*X//5 and n % 216 == r
    assert (n-s)%343 == (n-t)%343 == 49
    assert (n-s)%43 and (n-t)%43
    assert n == s+49*p*u == t+49*q*v
    assert prime(p) and prime(q) and p%4 == q%4 == 1
    assert p != q and min(p,q) > z
    assert 3*u >= z and 3*v >= z and max(u,v) < z
    assert gcd(u,v) == gcd(u,h) == gcd(v,h) == g
    inert_square_root(u)
    assert inert_square_root(v) == d
    assert gcd(u,d*d) == gcd(h,u,d*d)

print("five true balanced double marks and exact gcd gates passed")