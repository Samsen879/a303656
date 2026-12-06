from fractions import Fraction as F
from math import gcd, isqrt

def divisors(n):
    lo = [d for d in range(1,isqrt(n)+1) if n%d == 0]
    return lo + [n//d for d in reversed(lo) if d*d != n]

def mu(n):
    sign, p = 1, 2
    while p*p <= n:
        if n%p == 0:
            n //= p
            if n%p == 0:
                return 0
            sign = -sign
        p += 1
    return -sign if n > 1 else sign

def c(d,h):
    return sum(r*mu(d//r) for r in divisors(gcd(d,h)))

def b(d):
    return 1 if d%2 else (4 if d%4 == 0 else 0)

pairs = [(3+1,1+1), (1+5,1+1), (3**4+5**3,3**2+5)]
for Q in (12,36,360):
    N = [0]*Q
    for x in range(Q):
        for y in range(Q):
            N[(x*x+y*y)%Q] += 1
    for s,t in pairs:
        h = abs(s-t)
        direct = F(sum(N[r]*N[(r+h)%Q] for r in range(Q)), Q**3)
        modes = sum(F(b(d)*c(d,h),d*d) for d in divisors(Q))
        assert direct == modes
        print(Q,h,modes)
