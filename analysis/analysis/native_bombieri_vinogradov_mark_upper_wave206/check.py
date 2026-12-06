from fractions import Fraction as F
from math import gcd, isqrt

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

s, t = 3**10 + 5**4, 3**8 + 5**8
n, p, u, q, v = 3441583151, 11497, 6109, 11813, 5945
X, z = 49*10**8, 10**4
assert 3*X//5 < n <= 4*X//5 and n % 216 == 71
assert (n-s)%343 == (n-t)%343 == 49
assert (n-s)%43 and (n-t)%43
assert n == s+49*p*u == t+49*q*v
assert min(p,q)>z and p!=q
assert u == 41*149 and v == 41*5*29
assert all(prime(i) and i%4==1 for i in (p,q,41,149,5,29))

M, g = 1512*43, gcd(u,v)
a,b,h1 = u//g,v//g,(t-s)//(49*g)
assert g == 41 and a*p-b*q == h1 and gcd(a*b,h1)==1

d = 5*11
assert gcd(b,d)==5 and gcd(d,M*a*h1)==1
k = (-q*pow(a*M,-1,d)) % d
P,Q = p+b*M*k,q+a*M*k
assert k==48 and Q%d==0
assert (a*P-h1)%(b*d)==0 and gcd(P,M*b*d)==1
assert M*b*d == 518502600

for ell in (5,11):
    lifts = [j for j in range(ell) if (p+b*M*j)%ell]
    hits = [j for j in lifts if (q+a*M*j)%ell==0]
    assert F(len(hits),len(lifts)) == F(1,ell if b%ell==0 else ell-1)

assert (1-F(1,3))**2/(4*(F(1,2)-F(1,3))) == F(2,3)
print("true double mark, shared modulus, and both local densities passed")