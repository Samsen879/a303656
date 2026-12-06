from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt

def orbit(base, start, step, m):
    first, ratio = pow(base,start,m), pow(base,step,m)
    out = [first]
    x = first*ratio % m
    while x != first:
        out.append(x)
        x = x*ratio % m
    return out

def hist(m, d):
    counts = Counter((a+b)%m for a,b in product(
        orbit(3,8,8,m), orbit(5,d,216,m)))
    total = sum(counts.values())
    return {a:F(v,total) for a,v in counts.items() if a%7 != 1}

m = 7*19*31
S, T = hist(m,8), hist(m,80)
assert sum(S.values()) == sum(T.values()) == F(2,3)

def gram(ps):
    return sum(a*b*prod(F(p*(p-2+int((x-y)%p==0)),(p-1)**2)
                        for p in ps)
               for x,a in S.items() for y,b in T.items())

def profile(hist, n):
    return sum(w for x,w in hist.items()
               if (n-x)%19 and (n-x)%31) * F(19*31,18*30)

joint = gram((19,31))
assert gram((19,)) == F(1957,4374)
assert gram((31,)) == F(3007,6750)
assert joint == F(8827343,19683000)
assert joint-gram((19,))*gram((31,))/F(4,9) == F(589,39366000)
assert joint == sum(profile(S,n)*profile(T,n)
                    for n in range(19*31))/(19*31)

n = 600000004871
assert 600000000000 < n <= 600000010000 and n%1512 == 71

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

rows = ((8,  (5,119999921537), (4017,774586)),
        (24, (5,241,263543633), (60994,560223)))
assert sum(len(fs) for c,fs,xy in rows) == 5
for c, fs, xy in rows:
    u = n-3**c-5**8
    assert all(p%4==1 and prime(p) for p in fs)
    assert u == prod(fs) == sum(v*v for v in xy)
    print("representation", (*xy, c, 8))

# Rational lower bound for the required saving, using pi > 333/106.
assert F(333,212)-1/(1-F(22689,10**8)) > F(1141,2000)
print("joint", joint, "target", n)
