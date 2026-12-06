from fractions import Fraction as Q
from math import gcd, isqrt, lcm

def model(C, u):
    M, a = C-u*u, u*u+1
    F = a*a-4*C
    return M, F, 2*a*M, M*M*F, 16*M*M*C

def add(P, U, a):
    x,y = map(Q,P)
    z,t = map(Q,U)
    slope = (t-y)/(z-x)
    w = slope*slope-a-x-z
    return w, slope*(x-w)-y

def lifts(R, A):
    w,v = map(Q,R)
    h = Q(isqrt(w.numerator),isqrt(w.denominator))
    assert h*h == w and h
    return (w-A+v/h)/2, (w-A-v/h)/2

def known_lifts(C, u):
    M,F,A,D,Dp = model(C,u)
    P,U = (4*M,8*M*M),(4*M*u*u,8*M*M*u)
    assert all(v*v == w*(w*w-2*A*w+Dp) for w,v in (P,U))
    R = add(P,U,-2*A)
    assert R[0] == Q(2*M,u+1)**2
    xs = lifts(R,A)
    assert set(xs) == {-M*(u+1)**2,Q(-M*F,(u+1)**2)}
    return xs

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M,F,A,D,Dp = model(C,u)
assert rem == 0 and C.bit_length() == 832 and F < 0
assert gcd(M,C) == gcd(M,F) == 1
assert all(isqrt(n)**2 != n for n in (M,C,-F,-M*F))
known_lifts(C,u)

C,u = 45,4
M,F,A,D,Dp = model(C,u)
Y,B = Q(19,5),Q(132,25)
X = Y*Y+u*u+1
assert X*X-M*B*B == 4*C
x,y = M*Y*Y,M*M*Y*B
assert y*y == x*(x*x+A*x+D)
R = (y/x)**2,y*(D-x*x)/(x*x)
assert R == (Q(14653584,9025),Q(-6904502352,857375))
assert R[1]**2 == R[0]*(R[0]**2-2*A*R[0]+Dp)
assert x in lifts(R,A) and x/M == Y*Y
assert set(known_lifts(C,u)) == {-725,Q(-3161,25)}

r = B*(X+2*u)/(B*B+4)
s = (u*B*B-2*X)/(B*B+4)
d = lcm(r.denominator,s.denominator)
assert (d,r*d,s*d) == (293,1914,447)

def divrem(a,b):
    x,y = a
    u,v = b
    n = u*u+v*v
    c = (2*(x*u+y*v)+n)//(2*n)
    e = (2*(y*u-x*v)+n)//(2*n)
    return (c,e),(x-c*u+e*v,y-c*v-e*u)

z = int(d*r),int(d*s)
g,h = z,(d*d,0)
while h != (0,0):
    g,h = h,divrem(g,h)[1]
out,rem = divrem(z,g)
assert rem == (0,0) and sum(k*k for k in g) == d*d
assert out == (3,-6) and sum(k*k for k in out) == C
assert 1805 == 19**2+38**2 and 1805%19**2 == 0 < 1805%19**3
assert pow(-17%19,9,19) == 18
print("literal known-span obstruction verified; rational control:", out)
