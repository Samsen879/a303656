from fractions import Fraction as F
from math import isqrt
from rational import trace_band, n_band, integer_band

J, B, p, r = 24, 401, 801, 40
q = 5**J
k = (q+40)//80
x, y = 1599*k-20*q, 80*k-q
delta, C = abs(x-20*y), 20*x+y
cs = (C-B, C+B)
assert p*p-B*r*r == 1

for z in (-1, 0, 1):
    a, b = x+20*z, y+z
    assert abs(a-20*b) == delta and 20*a+b == C+B*z
    v = (a+20*q)**2+(b+q)**2
    assert (isqrt(v)**2 == v) == (z == 0)
    if z == 0:
        assert v == (1601*k)**2

l, h = (B+F(c,q) for c in cs)
t = F(delta,q)**2
tight = 2*l+t/(2*l+t/(2*l)), 2*h+t/(2*h)

def cells(band):
    return [integer_band(J,delta,(p,r),n,band)
            for n in n_band(J,B,delta,(p,r),band)]

assert list(n_band(J,B,delta,(p,r),tight)) == [1,2]
assert sum(max(0,b-a+1) for a,b in
           cells(trace_band(J,B,delta,cs))) == 7257806
assert cells(tight) == [(20*delta,20*delta),(-20*delta,-20*delta)]

X,Y = -20*delta,delta
assert X*X-B*Y*Y == -delta**2
assert 2*X*X == delta**2*(p-1)
for _ in range(2):
    X,Y = p*X+B*r*Y, r*X+p*Y
assert X-B*q == C and C not in cs and Y == 1601*k
print("B=401, J=24: 7257806 -> 2 -> 1 canonical -> 0 on literal two C labels")
