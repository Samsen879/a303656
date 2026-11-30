from fractions import Fraction as F
from math import gcd, isqrt, lcm

def mul(a, b):
    x,y = a
    s,t = b
    return x*s-y*t, x*t+y*s

def qr(a, b):
    x,y = mul(a, (b[0],-b[1]))
    n = sum(z*z for z in b)
    q = (2*x+n)//(2*n), (2*y+n)//(2*n)
    s,t = mul(q,b)
    return q, (a[0]-s,a[1]-t)

def recover(u, C, Y, B):
    M, X = C-u*u, Y*Y+u*u+1
    assert X*X-M*B*B == 4*C
    x = B*(X+2*u)/(B*B+4)
    y = (u*B*B-2*X)/(B*B+4)
    d = lcm(x.denominator,y.denominator)
    z = int(d*x),int(d*y)
    assert gcd(*z,d) == 1 and sum(t*t for t in z) == C*d*d
    a,b = z,(d*d,0)
    while b != (0,0):
        a,b = b,qr(a,b)[1]
    out,r = qr(z,a)
    assert r == (0,0) and sum(t*t for t in a) == d*d
    assert sum(t*t for t in out) == C
    return out,d

assert recover(4,45,F(19,5),F(132,25)) == ((3,-6),293)

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M,a = C-u*u,u*u+1
assert rem == 0 and C.bit_length() == 832 and M > 0
assert gcd(C,u*a) == gcd(M,2*u*(u-1)) == 1
i = pow(2,(M-1)//4,M)
assert (i*i+1)%M == 0
Y = (u-1)*i % M
assert ((Y*Y+a)**2-4*C)%M == 0
assert gcd(4*Y*(Y*Y+a),M) == 1
for q,Y in [(8,0),(3,0),(5,2)]:
    assert gcd(M,q) == 1 and ((Y*Y+a)**2-4*C-M)%q == 0

assert all(19%d for d in range(2,isqrt(19)+1))
assert 1805 == 19**2+38**2 and 1805%19**2 == 0 and 1805%19**3
assert pow(-17%19,9,19) == 18
assert 21%3 == 0 and 21%9 != 0  # raw nonnorm control
print("Rational control: (3,-6), denominator 293. Literal support audited.")
