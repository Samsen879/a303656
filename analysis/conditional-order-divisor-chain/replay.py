from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt

A, B, coeff = 9, 5**18, 5**4

def orbit(base, m):
    seen, x = {}, 1 % m
    while x not in seen:
        seen[x] = len(seen)
        x = x*base % m
    return list(seen)[seen[x]:]

def energy(m, U, V):
    c = Counter((x+coeff*y) % m for x in U for y in V)
    return F(sum(n*n for n in c.values()), (len(U)*len(V))**2)

def rho(m):
    return energy(m, orbit(A,m), orbit(B,m))

m = 31*11**2
assert tuple(len(orbit(b,31)) for b in (A,B)) == (15,1)
assert tuple(len(orbit(b,m)) for b in (A,B)) == (15,55)
assert rho(7*m)/rho(7) == F(1,275)
assert rho(7*23**2)/rho(7) == F(61,30613) > F(1,253**2)

def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

p,q,h = 1048583,35831,17915
assert all(map(prime, (p,q,3583)))
assert 35801 < q < 2**20 < p and p%4 == q%4 == 3
assert h == (q-1)//2 == 5*3583 and gcd(p-1,q*h) == 1
for b in (A,B):
    assert pow(b,h,q) == 1 and pow(b,h,q*q) != 1
    assert all(pow(b,h//r,q) != 1 for r in (5,3583))

X = F(2**80)+F(1,2)
lo = 80*F(693147,10**6)
hi = 80*F(693148,10**6)+F(1,2**81)
for a,b,L in ((F(10986,10000),F(10987,10000),49),
              (F(16094,10000),F(16095,10000),34)):
    assert L-1 < (F(99,100)*lo-F(13863,10000))/b
    assert (F(99,100)*hi-F(13862,10000))/a < L

def finite(d):
    return energy(d, [pow(A,i,d) for i in range(25)],
                     [pow(B,j,d) for j in range(2)])

assert finite(7*m)/finite(7) == F(45,418) < F(1,8)
floor = lambda x: x.numerator//x.denominator
assert floor(2*X-626)-floor(X-626) == floor(2*X)-floor(X) == 2**80+1

from functools import cache
@cache
def orders(x):
    return tuple(len(orbit(b,x)) for b in (A,B))
@cache
def residual(x):
    return tuple(o//gcd(o,t) for o,t in zip(orders(x),orders(7)))
@cache
def chain(x):
    if x==1: return 1
    return max(chain(x//r)*max(a//b for a,b in zip(residual(x),residual(x//r)))
               for r in (11,23,31) if x%r==0)
assert residual(31)==(5,1) and residual(m)==(5,55)
assert chain(m)==275
assert chain(23**2)==253
assert F(h*h+1,2*h**3)>F(1,h*h)
print("Exact divisor-chain, overlap, and physical finite controls passed")
