from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

def cycle(a, q):
    seen, x = {}, 1 % q
    while x not in seen:
        seen[x] = len(seen)
        x = a*x % q
    return tuple(seen)[seen[x]:]

def hist(a, b, q):
    return Counter((x+y) % q for x,y in product(cycle(a,q), cycle(b,q)))

def rho(a, b, q):
    c = hist(a,b,q)
    return F(sum(v*v for v in c.values()), sum(c.values())**2)

def gain(a, b, ps):
    q = 8*prod(ps)
    c = hist(a,b,q)
    def mu(x):
        return F((1,2,2,0,1,2,0,0)[x % 8], 8)*prod(
            F(p+1 if x % p else 1,p*p) for p in ps)
    return q*sum((sum(v*mu(r-x) for x,v in c.items())/sum(c.values()))**2
                 for r in range(q))

def r(n):
    if n < 0:
        return 0
    s = range(-isqrt(n),isqrt(n)+1)
    return sum(x*x+y*y == n for x,y in product(s,s))

def window(X, m, l):
    h = m-l
    def prefix(Y):
        return sum(r(j)*r(j+h) for j in range(1,Y+1))
    v = prefix(2*X-m)-prefix(X-m)+(X<m<=2*X)*r(h)
    assert v == sum(r(n-m)*r(n-l) for n in range(X+1,2*X+1))
    return v

for a,b,p in [(3,5,3),(7,13,7)]:
    assert rho(a,b,8*p) == F(1,4)
    assert rho(a,b,8)*rho(a,b,p) == F(1,8)
assert gain(3,5,[3]) == F(155,144)
assert gain(7,13,[3,7]) == F(3047,2352)
assert 3+5**2 == 3**3+1 == 28
assert window(15,3+5**2,1+1) == window(14,3+5**2,1+1) == 8
assert window(15,3+5**2,3**3+1) == 33
assert window(26,7**2+1,1+13) == 36
