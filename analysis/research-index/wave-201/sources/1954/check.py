from math import gcd, isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

s, t = 3**10 + 5**4, 3**8 + 5**8
X, z = 49*10**8, 10**4
assert s % 343 == t % 343 == 335
h = (t-s)//49
assert h == 6888 < z

for r, u, v, n, p, q in (
    (71,  41, 41, 2982904343,  1484741, 1484573),
    (71,   5, 13, 2978607239, 12157337, 4675369),
    (179, 41, 41, 2969235107,  1477937, 1477769),
    (179,  5, 13, 2985830819, 12186821, 4686709),
):
    assert 3*X//5 < n <= 4*X//5 and n % 216 == r
    assert (n-s) % 343 == (n-t) % 343 == 49
    assert (n-s) % 43 and (n-t) % 43
    assert n == s+49*p*u == t+49*q*v
    assert p != q and min(p,q) > z
    assert all(prime(a) and a % 4 == 1 for a in (p,q,u,v))
    g = gcd(u,v)
    assert gcd(h,u) == gcd(h,v) == g
    assert gcd((u//g)*(v//g),h//g) == 1

s, t = 3**1176+5**8, 3**2352+5**3536
assert s % 343 == t % 343 == 292
assert s % 43 == t % 43 == 14
assert (t-s) % 49 == 0
h = (t-s)//49
assert h % 5 == 0
# u=5, v=1 would force q=5p-h to be divisible by 5.
assert gcd(5,h) == 5
print("four true double marks and the selected-phase gcd veto passed")