from fractions import Fraction as F
from math import gcd, isqrt

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

s,t = 3**10+5**4, 3**8+5**8
n,p,u,q,v = 3356159687,11117,6161,14593,4693
h,M,l = (t-s)//49,1512*43,19
assert n == s+49*p*u == t+49*q*v
assert n%216 == 71 and (n-s)%343 == (n-t)%343 == 49
assert (n-s)%43 and (n-t)%43
assert min(p,q) > 10**4 and p != q and p%4 == q%4 == 1
assert u == 61*101 and v == 13*l*l
assert all(prime(k) for k in (p,q,13,l,61,101))
assert (p*u-h)%l**2 == 0 and (p*u-h)%l**3 == 4693

# An exact valuation-two residue is admitted, but its valuation-three
# lift is removed by the extra square-root divisor read.
j = (-((p*u-h)//l**2)*pow(u*M,-1,l)) % l
P = p+M*l*l*j
assert j == 7 and P == 164306549
assert (P*u-h)%l**3 == 0 and gcd(P,M*l**3) == 1
assert M*l**3 == 445944744
assert 49*u*(P-p) % (216*343*43) == 0

# Shared gcd: the extra lift is impossible when the coefficient
# has higher valuation than the gap, and ordinary otherwise.
assert all((l**4*k-l**2)%l**3 for k in range(1,l))
assert sum((3*l**2*k-l**2)%l**3 == 0 for k in range(1,l)) == 1

# Rational check of (pi/2)(1-sqrt(2/3)) < .289.
assert F(81649,100000)**2 < F(2,3)
assert F(11,7)*(1-F(81649,100000)) < F(289,1000)
print("true inert-square hit, exact lift gates, and coefficient check passed")