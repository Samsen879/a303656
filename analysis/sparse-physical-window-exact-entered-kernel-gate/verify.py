from collections import Counter
from fractions import Fraction as F
from math import isqrt

w, X = 2**16, F(4095, 2)
R = int(2*X)
assert 4*R <= w

def order3(m):
    u, k = 3 % m, 1
    while u != 1:
        u, k = u*3 % m, k+1
    return k

def kernel(q, h):
    sq = Counter(a*a % q for a in range(q))
    return F(sum(c*sq[(h-b) % q] for b,c in sq.items()),q)

def powers(a):
    u = 1
    while u <= R:
        yield u
        u *= a

tags = Counter(a+b for a in powers(3) for b in powers(5) if a+b <= R)
for p,v,s,n in [(283,1,2812,2529), (283,1,2812,3095), (43,2,206,2055)]:
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert X < n <= 2*X and tags[s] == 1 and n not in tags
    k = order3(p**(v+1))
    assert p**v <= w and p**(v+1) > 40000 and k > w
    h = n-s
    k2, kp = kernel(16,h), kernel(p**v,h)
    print(s,n,h,k,k2,kp,2*k2*kp/(1+F(1,p)))
