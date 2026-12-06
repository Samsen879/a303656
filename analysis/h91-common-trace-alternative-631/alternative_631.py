from fractions import Fraction as F
from math import gcd, isqrt, prod

def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

def add(P,Q,m=None):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x == u and (y+v if m is None else (y+v)%m) == 0:
        return None
    a,b = (3*x*x-30*x+50,2*y) if x == u else (v-y,u-x)
    s = F(a,b) if m is None else a*pow(b,-1,m)%m
    h = s*s+15-x-u
    j = s*(x-h)-y
    return (h,j) if m is None else (h%m,j%m)

def mul(n,P):
    Q = None
    while n:
        if n&1:
            Q = add(Q,P)
        n //= 2
        if n:
            P = add(P,P)
    return Q

def mod(a,m):
    a = F(a)
    return a.numerator*pow(a.denominator,-1,m)%m

def D(x):
    return 5*(x*x-20*x+50)

def Zof(Q):
    x,y = Q
    return F(2*y,D(x))

def H(z):
    return 1000*z**4+360*z*z+73

P = (1,6)
assert P[1]**2 == P[0]*(P[0]-5)*(P[0]-10)
assert mul(2,P) == (F(2401,144),F(-62279,1728))
assert tuple(mod(c,49) for c in mul(2,P)) == (0,0)
assert (2*P[1]*pow(D(P[0]),-1,7))%7 == 5

panel = prod(l for l in range(3,1024,4) if prime(l))
zs = [Zof(mul(n,P)) for n in (2,4,6,8)]
assert [gcd(H(z).numerator,panel) for z in zs] == [1,1,1,631]
p = 631
q = p*p
assert prime(p) and p%4 == 3

x,y = mul(8,P)
s = x/y
Z = zs[-1]
A = (1+5*s*s)/(1-5*s*s)
B = ((2*x-15)*s*s-1)/(1-5*s*s)
assert A*A == 1+125*Z*Z and B*B == 1+250*Z*Z
assert mod(Z,49) == 0
assert tuple(mod(c,q) for c in (x,y,Z,A,B)) == (319741,309360,243764,374961,11731)
assert all(mod(c,p) for c in (Z,A,B))
assert mod(H(Z),q) == p*414
assert mod(H(zs[0]),p) == 327

Q = None
hits = {}
for n in range(1,159):
    Q = add(Q,P,p)
    assert (Q is None) == (n == 158)
    if Q is not None:
        x,y = Q
        if D(x)%p:
            z = 2*y*pow(D(x),-1,p)%p
            if H(z)%p == 0:
                hits[n] = (x,y,z)
assert hits == {8:(455,170,198),71:(40,504,198),
                87:(40,127,433),150:(455,461,433)}

Q = None
for _ in range(79):
    Q = add(Q,P,q)
assert Q == (5,591*p)
lam = (2*591*pow(-25,-1,p))%p
assert lam == 508

x,y = (mod(c,q) for c in mul(166,P))
z = 2*y*pow(D(x),-1,q)%q
assert (x,y,z,H(z)%q) == (209947,188839,265218,p*583)
step = (583-414)%p
j0 = -414*pow(step,-1,p)%p
M = 158*p
assert (step,j0,M,(8+158*j0)%M,(-8-158*j0)%M) == (
    169,468,99698,73952,25746)
print("candidate gcds: 1 1 1 631")
print("seed v_631=1, residue:", mod(H(Z),q))
print("frozen hits mod 158: +-8")
print("valuation-one exclusions mod 99698: 73952 25746")
