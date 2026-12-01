from fractions import Fraction
from math import gcd, isqrt

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
assert 173**2+100**2 == 39929
T = 39929*C

def nearest(T):
    a = isqrt(T)
    M = T-a*a
    assert M > 0 and gcd(T,M) == 1 and T%24 == 1
    return a,M

def mul(T,z,w):
    a,b = z
    c,d = w
    return a*c+T*b*d,a*d+b*c

a,M = nearest(T)
assert (T.bit_length(),a.bit_length(),M.bit_length(),(M*T).bit_length()) == (
    848,424,424,1271)
assert isqrt(M)**2 != M

assert nearest(337) == (18,13)
x,y = 18,416
assert y*y == 13*(x*x-337)*(x*x-4*337)
u,v = (Fraction(k,y) for k in mul(337,mul(337,(18,1),(x,1)),(x,2)))
assert u*u-337*v*v == -1
assert (u/v,1/v) == (Fraction(18081,985),Fraction(208,985))
assert (u/v)**2+(1/v)**2 == 337

assert nearest(721) == (26,45)
assert 721 == 7*103 and 721%49 != 0 and pow(45,3,7) == 6
assert nearest(193) == (13,24) and 193 == 7**2+12**2
print("PASS: literal hypotheses, positive witness, and odd-inert control")
