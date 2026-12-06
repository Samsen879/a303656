from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def order(g, p):
    n = d = p-1
    for q in range(2, isqrt(n)+1):
        if n % q == 0:
            while d % q == 0 and pow(g, d//q, p) == 1:
                d //= q
            while n % q == 0:
                n //= q
    while n > 1 and d % n == 0 and pow(g, d//n, p) == 1:
        d //= n
    return d

orders = {p:(order(9,p),order(pow(5,18,p),p))
          for p in range(7,49712,4) if prime(p)}

def shared(p):
    return tuple(lcm(*(gcd(x,y[i]) for q,y in orders.items() if q < p))
                 for i,x in enumerate(orders[p]))

def up(n,d):
    return (n+d-1)//d

R = inv = 10**24
rows = {}
for p,(A,B) in orders.items():
    if p > 35801:
        break
    if p > 7:
        rows[p] = up(inv*p,(p-1)**2*max(A,B))
    inv = up(inv*p,p-1)
assert (sum(rows.values()),rows[11]) == (
    56699648695745729787252,25666666666666666666667)
C7 = F(sum(rows.values()),R)+F(273,10**6)
C11 = C7-F(rows[11],R)

def steps(p):
    A,B = orders[p]
    h = Counter((pow(9,u,p)+pow(5,18*v,p))%p
                for u,v in product(range(A),range(B)))
    return [F(p,p-1)*(1-F(h[t],A*B)) for t in range(p)]

assert orders[7] == (3,1) and orders[11] == (5,5)
z7,z11 = steps(7),steps(11)
law = []
for z in z7:
    if z == F(7,9):
        law.extend((F(1,77),z*w,C11) for w in z11)
    else:
        law.append((F(1,7),z,C7))
assert sum(a*z for a,z,c in law) == 1
first = sum(C7/(z+C7) for z in z7)/7
adaptive = sum(a*c/(z+c) for a,z,c in law)
pooled = 1-1/sum(a*z*(z+c) for a,z,c in law)
out = tuple(up(10**12*x.numerator,x.denominator)
            for x in (first,adaptive,pooled))
assert out == (55856193847,43209544928,79043371434)
print("stop at 7, adaptive, pooled at 10^12:",*out)
