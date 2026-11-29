from fractions import Fraction as F
from math import gcd, isqrt

P = (1,6)

def add(P,Q,p=None):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x == u and (y+v if p is None else (y+v)%p) == 0:
        return None
    a,b = (3*x*x-30*x+50,2*y) if x == u else (v-y,u-x)
    s = F(a,b) if p is None else a*pow(b,-1,p)%p
    h = s*s+15-x-u
    j = s*(x-h)-y
    return (h,j) if p is None else (h%p,j%p)

def mul(n):
    Q,R = None,P
    while n:
        if n&1:
            Q = add(Q,R)
        n //= 2
        if n:
            R = add(R,R)
    return Q

def V(x):
    return x*x-20*x+50

def mod(a,m):
    a = F(a)
    return a.numerator*pow(a.denominator,-1,m)%m

def trace(n):
    x,y = mul(n)
    return F(2*y,5*V(x))

def t(z):
    return 500*z**4+180*z*z

def H(e,z):
    return 2*t(z)+e

# Local arithmetic in the denominator and adjacent-factor proofs.
sq8 = {a*a%8 for a in range(8)}
assert not any((a-5)%8 in sq8 and (a-10)%8 in sq8 for a in sq8)
assert [V(a) for a in (0,5,10)] == [50,-25,-50]
assert {200*b**4%16 for b in range(16)} == {0,8}
assert {8*b**4%5 for b in range(1,5)} == {3}
assert {(1-v)%16 for v in (0,8)} & {1,15} == {1}

# Exact rational common-trace and denominator control.
x,y = mul(8)
d = isqrt(x.denominator)
assert d*d == x.denominator
m = x.numerator
k0 = F(y*d**3)
assert k0.denominator == 1
k = k0.numerator
assert gcd(m,d) == 1 and m%2 and m%5 and d%2 == 0
assert k*k == m*(m-5*d*d)*(m-10*d*d)
C = m*m-20*m*d*d+50*d**4
assert C%8 == 1 and gcd(C,10*k*d) == 1
Z = F(2*k*d,5*C)
s = x/y
A = (1+5*s*s)/(1-5*s*s)
B = ((2*x-15)*s*s-1)/(1-5*s*s)
assert Z == trace(8) and A*A == 1+125*Z*Z and B*B == 1+250*Z*Z
assert Z.denominator == abs(C)*(1 if d%5 == 0 else 5)
assert t(Z).denominator % abs(C)**4 == 0
assert mod(Z,49) == 0 and mod(H(73,Z),631**2) == 631*414
assert (Z.denominator.bit_length(),C%631) == (354,208)
assert tuple(mod(c,49) for c in mul(2)) == (0,0)
assert mod(t(trace(1)),7) == 5

# Recover the joint seed's exact second digits from two nearby
# evaluations per prime. The kernel parameter is additive mod p^2,
# so the second digit is affine in (n-r)/h.
n = 10752
out = []
for p,e,h,r,x0,chi in [(631,73,158,8,455,-1),
                       (227,37,114,36,102,-1),
                       (431,61,54,6,324,1)]:
    assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    Q, hits = None,[]
    for j in range(1,h+1):
        Q = add(Q,P,p)
        assert (Q is None) == (j == h)
        if Q is not None and j%2 == 0:
            u,v = Q
            if V(u)%p and H(e,2*v*pow(5*V(u),-1,p)%p)%p == 0:
                hits.append((j,u))
    assert hits == [(r,x0),(h-r,x0)]
    assert pow(V(x0),(p-1)//2,p) == chi%p
    assert n%h == r
    q = p*p
    first,next_ = [mod(H(e,trace(j)),q) for j in (r,r+h)]
    assert not first%p and not next_%p
    out.append((first//p+(next_-first)//p*((n-r)//h))%p)
assert out == [548,76,427]
print("n=8: denominator bits", Z.denominator.bit_length(), "C mod 631", C%631)
print("n=10752: three valuation-one digits",out)
