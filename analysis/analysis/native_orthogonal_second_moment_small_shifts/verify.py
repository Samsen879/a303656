from fractions import Fraction as F
from math import prod

s, t = 3**4 + 1, 3**6 + 5**2

def b2(n):
    assert n > 0
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if p % 4 == 3 and e % 2:
            return False
        p += 1
    return n % 4 != 3

def local(p, n):
    n %= p*p
    return F(1) if n == 0 else F(p+1,p) if n % p else F(0)

assert prod(sum(local(p,j)*local(p,j+t-s) for j in range(p*p))
            / (p*p) for p in (7,11)) == F(46080,41503)

for r, expected in [(71,(279,282,172)), (179,(277,270,167))]:
    xy = [(b2(r+216*k-s), b2(r+216*k-t)) for k in range(1000,1500)]
    assert (sum(x for x,y in xy), sum(y for x,y in xy),
            sum(x and y for x,y in xy)) == expected
