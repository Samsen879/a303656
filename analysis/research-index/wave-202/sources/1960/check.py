from fractions import Fraction as F
from math import gcd, isqrt

def vp(n, p):
    if not n:
        return 99
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a

for p,h in ((5,1),(5,5),(11,11),(11,121)):
    q = p**3
    counts = {(i,j):0 for i in range(3) for j in range(3)}
    for x in range(q):
        key = vp(x,p),vp(x-h,p)
        if key in counts:
            counts[key] += 1
    for (i,j),count in counts.items():
        k,t = min(i,j),vp(h,p)
        compatible = k <= t and (i == j or k == t)
        nu = 2 if i == j and k == t else 1
        expected = F(p-nu,p**(max(i,j)+1)) if compatible else 0
        assert F(count,q) == expected

s,t = 3**10+5**4,3**8+5**8
X,z = 49*10**8,10**4
n,p,u,q,v = 3441583151,11497,6109,11813,5945
h,g = (t-s)//49,gcd(u,v)
assert h == 6888 and g == 41
assert u == 41*149 and v == 41*5*29
assert n == s+49*p*u == t+49*q*v
assert 3*X//5 < n <= 4*X//5 and n%216 == 71
assert (n-s)%343 == (n-t)%343 == 49
assert (n-s)%43 and (n-t)%43
assert p != q and min(p,q)>z
assert all(j%4==1 and all(j%d for d in range(2,isqrt(j)+1))
           for j in (p,q,41,149,5,29))
a,b = u//g,v//g
assert a*p-b*q == h//g and gcd(a*b,h//g)==1
M = 1512*43
assert n+49*u*b*M == s+49*u*(p+b*M) == t+49*v*(q+a*M)
assert (49*u*b*M) % (216*343*43) == 0
print("local valuation masses and genuine switched double mark passed")