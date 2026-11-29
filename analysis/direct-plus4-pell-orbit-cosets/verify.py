from fractions import Fraction as F
from math import gcd, isqrt, lcm

I = (1, 0)

def mul(a, b, D, M=None):
    y, w = a
    v, s = b
    c = (y*v+D*w*s, y*s+w*v)
    return c if M is None else tuple(x % M for x in c)

def power(a, n, D, M=None):
    b = I
    while n:
        if n & 1:
            b = mul(b, a, D, M)
        a = mul(a, a, D, M)
        n //= 2
    return b

def order(a, D, M, bound):
    assert power(a, bound, D, M) == I
    return next(d for d in range(1, bound+1)
                if bound % d == 0 and power(a, d, D, M) == I)

def t(z):
    return 500*z**4+180*z*z

def red(x, M):
    x = F(x)
    return x.numerator*pow(x.denominator, -1, M) % M

def roots(p, e):
    return [z for z in range(p) if (t(z)+e) % p == 0]

def eadd(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and y == -v:
        return None
    s = (3*x*x-140*x+1525)/(2*y) if P == Q else (v-y)/(u-x)
    h = s*s+70-x-u
    return h, s*(x-h)-y

def chart(n):
    P, Q = (F(25), F(100)), None
    while n:
        if n & 1:
            Q = eadd(Q, P)
        n //= 2
        if n:
            P = eadd(P, P)
    x, y = Q
    X = F(isqrt(x.numerator), isqrt(x.denominator))
    assert X*X == x and y*y == x*(x*x-70*x+1525)
    sigma = y/(2*x)
    lam = 5-sigma*sigma
    q = 2*X.numerator*X.denominator
    D = lam*q*q
    assert D.denominator == (q*sigma).denominator == 1
    assert D > 0 and isqrt(int(D))**2 != D
    assert (q*X).denominator == 1
    assert (45-x)**2+4*x*lam == 500
    return lam, q

def gate_rows(lam):
    p = 179
    M = p*p
    L = red(lam, M)
    assert L % p
    bound = p-1 if pow(L, (p-1)//2, p) == 1 else p+1
    rows = set()
    for z in roots(p, 32):
        for y in range(p):
            if (y*y-1-L*z*z) % p:
                continue
            d = order((y,z), L, p, bound)
            lift = power((y,z), p*pow(p,-1,d), L, M)
            assert tuple(v%p for v in lift) == (y,z)
            assert (lift[0]**2-L*lift[1]**2)%M == 1
            assert power(lift,d,L,M) == I
            assert y % p and (2000*z**3+360*z)%p
            rows.add((d, (t(lift[1])+32)%M))
    return sorted(rows)

assert roots(31,9) == [3,15,16,28]
assert roots(179,32) == [24,155]
for p in (31,179):
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
expected = [
    (4,30,35,16,118,[]),
    (10,25,104,16,139,[(89,8950),(178,8950)]),
    (24,0,48,None,23,[(60,4475)])
]
for j,r31,r179,l31,l179,rows in expected:
    lam,q = chart(j)
    assert (q%31,q%179) == (r31,r179)
    assert red(lam,179) == l179
    if r31:
        assert red(lam,31) == l31
    assert gate_rows(lam) == rows
    print(j,(r31,r179),rows)

beta = (9,4)
assert 9**2-5*4**2 == 1
def z(n,M):
    return power(beta,n,5,M)[1]*pow(5,-1,M)%M

for p,h,h2 in [(31,5,155),(179,89,15931)]:
    assert order(beta,5,p,h) == h
    assert order(beta,5,p*p,h2) == h2
assert all((t(z(n,31))+9)%31 for n in range(5))
assert (34**2-1-125*77**2)%961 == 0
assert (t(77)+9)%961 == 155
assert (t(z(30,179**2))+25)%179**2 == 179*88
assert power(beta,10,5,5) == I
assert lcm(15931,10) == 159310

for n,residue in [(320,10561),(120470,0),(86010,179*112)]:
    assert n%10 == 0 and (t(z(n,31))+9)%31 != 0
    assert (t(z(n,179))+25)%179 == 172
    assert (t(z(n,179**2))+32)%179**2 == residue
    print(n,residue)
assert 320%89 == 120470%89 == 53
R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
assert (86010-R)%15931 == 0

Y,W = power(beta,320,5)
Z,r = divmod(W,5)
assert r == 0 and Y*Y-125*Z*Z == 1 and Y%5 == 1
a = 10*Z*Z+4*(1-Y)//5
b = 20*Z*Z+(8+2*Y)//5
assert a*a+b*b == t(Z)+4

n = 1529696
assert n%155 == 1 and n%15931 == 320
assert gcd(155,10) == 5 and n%5 == 1
assert power(beta,n,5,5)[1] != 0
print("OK")

