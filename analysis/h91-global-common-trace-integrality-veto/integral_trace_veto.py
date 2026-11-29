from fractions import Fraction as F
from math import gcd, isqrt, prod

roots = (0,5,10)
P = F(1),F(6)

def f(x):
    return x*(x-5)*(x-10)

def V(x):
    return x*x-20*x+50

def add(Q,R):
    x,y = Q
    u,v = R
    if x == u and y == -v:
        return None
    s = (v-y)/(u-x) if x != u else (3*x*x-30*x+50)/(2*y)
    X = s*s+15-x-u
    return X,s*(x-X)-y

def trans(Q,a):
    x,y = Q
    b = prod(a-c for c in roots if c != a)
    return a+b/(x-a),-b*y/(x-a)**2

def zfun(Q):
    x,y = Q
    return 2*y/(5*V(x))

def t(z):
    return 500*z**4+180*z*z

def roots_ab(Q):
    x,y = Q
    s = x/y
    return (1+5*s*s)/(1-5*s*s),((2*x-15)*s*s-1)/(1-5*s*s)

def curve(Z,A,B):
    s = 5*Z/(A+1)
    v = B*(1-5*s*s)
    x = (v+1)/(2*s*s)+F(15,2)
    return x,x/s

def sqrtq(z):
    a,b = isqrt(z.numerator),isqrt(z.denominator)
    assert (a*a,b*b) == (z.numerator,z.denominator)
    return F(a,b)

def half(Q):
    x,y = Q
    a,b,c = [sqrtq(x-r) for r in roots]
    if a*b*c != -y:
        c = -c
    s,m = a+b+c,a*b+a*c+b*c
    return x+m,-y-s*m

def residue(z,m):
    return z.numerator*pow(z.denominator,-1,m)%m

def val(n,p):
    assert n
    a = 0
    while n%p == 0:
        a += 1
        n //= p
    return a

def vq(z,p):
    return val(z.numerator,p)-val(z.denominator,p)

def denominator(Q):
    x,y = Q
    d = isqrt(x.denominator)
    m = x.numerator
    k = y*d**3
    assert d*d == x.denominator and k.denominator == 1
    k = k.numerator
    assert m%2 and m%5 and sqrtq(x) == F(isqrt(m),d)
    assert k*k == m*(m-5*d*d)*(m-10*d*d)
    C = m*m-20*m*d*d+50*d**4
    assert gcd(C,10*k*d) == 1
    Z = zfun(Q)
    assert Z == F(2*k*d,5*C)
    assert Z.denominator == abs(C)*(1 if d%5 == 0 else 5)
    assert t(Z).denominator % abs(C)**4 == 0
    return C,d

# Coefficients of V(a+beta/w) w^2 = V(a) V(a+w).
assert [V(a) for a in roots] == [50,-25,-50]
for a in roots:
    beta = prod(a-b for b in roots if b != a)
    assert V(a)**2 == beta**2
    assert (2*a-20)*beta == (2*a-20)*V(a)

def allowed(p,sign):
    sq = {a*a%p for a in range(p)}
    ssq = {sign*a%p for a in sq}
    return sorted(a for a in sq if (a-5)%p in ssq and (a-10)%p in ssq)

assert allowed(7,1) == [0] and allowed(7,-1) == [1]
assert allowed(8,1) == [] and allowed(8,-1) == [1]
assert {(1-5*d*d)%8 for d in range(0,8,2)} == {1,5}
assert {200*w**4%16 for w in range(16)} == {0,8}
assert {8*w**4%5 for w in range(1,5)} == {3}
assert pow(2,2,5) == 4

Q2 = add(P,P)
Q4 = add(Q2,Q2)
Q8 = add(Q4,Q4)
assert Q2 == (F(2401,144),F(-62279,1728))
for Q in (P,Q2,Q8):
    x,y = Q
    Z = zfun(Q)
    A,B = roots_ab(Q)
    assert y*y == f(x)
    assert A*A == 1+125*Z*Z and B*B == 1+250*Z*Z
    assert curve(Z,A,B) == Q
    for a,sign,cls in [(0,-1,2),(5,-1,5),(10,1,10)]:
        R = trans(Q,a)
        X,Y = R
        assert R == add(Q,(F(a),F(0))) and Y*Y == f(X)
        assert zfun(R) == sign*Z
        assert sqrtq(X/x/cls)**2 == X/x/cls
    C,d = denominator(Q)
    if Q == P:
        assert (C,d,Z,A,B) == (31,1,F(12,155),F(41,31),F(-49,31))
        assert residue(t(Z),7) == 5
    else:
        assert d%2 == 0 and C%8 == 1
        R = half(Q)
        assert add(R,R) == Q

Z2 = zfun(Q2)
assert Z2 == F(1494696,566395) and vq(t(Z2),7) == 4
X0,Y0 = trans(Q2,0)
assert X0 == F(7200,2401)
assert vq(X0,2)%2 == 1 and t(zfun((X0,Y0))) == t(Z2)
Z8 = zfun(Q8)
assert vq(t(Z8),7) >= 4
assert residue(2*t(Z8)+73,631**2) == 414*631
assert Z8.denominator.bit_length() == 354
print("negative branch Z:",zfun(P))
print("frozen rational non-double x:",X0,"v7(t):",vq(t(Z2),7))
print("631 rational control:",residue(2*t(Z8)+73,631**2))
