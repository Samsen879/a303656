from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm

Q = 216*65*7

def roots(m):
    return Counter((a*a+b*b)%m for a,b in product(range(m), repeat=2))

def order(a,m):
    x,d = a%m,1
    while x != 1:
        x,d = x*a%m,d+1
    return d

R = {p:roots(p) for p in (8,27,5,7,13,81)}
assert lcm(*(order(3,p) for p in (8,5,7,13))) == 12
assert lcm(*(order(5,p) for p in (8,27,7,13))) == 36
assert order(5,81) == 54
ds = [d for d in range(54) if pow(5,d,27)==11]
bs = [pow(5,d,81) for d in ds]
assert ds == [17,35,53] and bs == [11,38,65]
assert [R[81][i] for i in (0,27,54)] == [81,0,0]
print("d classes and mod-81 label residues",ds,bs)

rho = {}
for b in range(11,Q,216):
    total = 0
    for c,d in product(range(0,12,2),(17,35)):
        s = 3**(c+12)+5**d
        total += (R[8][(b-s)%8]*R[27][(b-s)%27]
                  *R[5][(b-s)%5]*R[7][(b-s)%7]*R[13][(b-s)%13])
    rho[b] = F(total,108*12*Q)
JQ = len(rho)
mean = sum(rho.values())/JQ
C = sum(x*x for x in rho.values())/JQ
assert (JQ,mean,C) == (455,F(1,162),F(2726903,65197969200))
print("Q fibers, common mean, cross magnitude",JQ,mean,C)
print("ordered cross total, each branch forced energy",-6*C,2*C)

# Literal actual-window control on one coarse fiber.
X,b = 2**20,32843
ns = [b+Q*k for k in range((X-b)//Q+1,(2*X-b)//Q+1)]
s,t = 3**2+5**2,3**10+5**4
assert (s,t)==(34,59674) and (b-s)%7==(b-t)%7==0
assert s%49!=t%49

def r2(n):
    if n < 0:
        return 0
    total = 0
    for x in range(isqrt(n)+1):
        y = isqrt(n-x*x)
        if y*y == n-x*x:
            total += (1+(x>0))*(1+(y>0))
    return total

def avg(v):
    return F(sum(v),len(v))

def dot(a,b):
    return avg([x*y for x,y in zip(a,b)])

def finer(v):
    mass,count = Counter(),Counter()
    for n,x in zip(ns,v):
        mass[n%49] += x
        count[n%49] += 1
    return [F(mass[n%49],count[n%49]) for n in ns]

a,c = [r2(n-s) for n in ns],[r2(n-t) for n in ns]
A,C1 = finer(a),finer(c)
raw = dot(a,c)
coarse = dot([x-avg(a) for x in a],[x-avg(c) for x in c])
digit = dot([x-avg(a) for x in A],[x-avg(c) for x in C1])
remaining = dot([x-y for x,y in zip(a,A)],
                [x-y for x,y in zip(c,C1)])
assert (len(ns),sum(a),sum(c),raw,coarse,digit,remaining) == (
    11,12,8,0,F(-96,121),F(-96,121),0)
print("literal window X, fiber, tags",X,b,s,t)
print("nonzero Gaussian samples",[(n,x) for n,x in zip(ns,a) if x],
      [(n,x) for n,x in zip(ns,c) if x])
print("raw, projected residual, one digit, remaining",
      raw,coarse,digit,remaining)
