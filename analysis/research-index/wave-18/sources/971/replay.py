from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
one = (1, 0)

def pell(n, q):
    def mul(a, b):
        x, y = a
        u, v = b
        return ((x*u+250*y*v) % q, (x*v+y*u) % q)
    a, b = one, (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, b)
        b = mul(b, b)
        n //= 2
    return a

def D(z):
    return 50*z**4+18*z*z+1

def t(z):
    return 10*D(z)-10

def inert(p):
    return p % 4 == 3 and all(p % j for j in range(2,isqrt(p)+1))

def vp(n,p):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e

def gmul(a,b):
    x,y = a
    u,v = b
    return (x*u-y*v, x*v+y*u)

def divnum(a,b):
    x,y = a
    u,v = b
    return x*u+y*v, y*u-x*v, u*u+v*v

def ggcd(a,b):
    while b != (0,0):
        x,y,n = divnum(a,b)
        q = ((2*x+n)//(2*n), (2*y+n)//(2*n))
        u,v = gmul(q,b)
        a,b = b,(a[0]-u,a[1]-v)
    return a

def clear(A,B,d,C):
    assert d > 0 and A*A+B*B == C*d*d
    g = gcd(gcd(A,B),d)
    A,B,d = A//g,B//g,d//g
    if d == 1:
        return A,B
    n = d*d
    r = A*pow(B,-1,n) % n
    assert r*r % n == n-1
    delta = ggcd((n,0),(r,1))
    x,y,den = divnum((A,B),delta)
    assert den == n and x % n == y % n == 0
    x,y = x//n,y//n
    assert x*x+y*y == C
    return x,y

assert pell(2*R,101) == (26,72) and pell(2*M,101) == one
z = pell(2*(R+6721*M),101**2)[1]
assert D(z) % 101**2 == 505

z = 72
H = 9+50*z*z
ell, rem = divmod(H-1659,5050)
assert rem == 0
a,b = 24+73*ell,1+3*ell
C = a*a-31*b*b
assert (a,b,C) == (3747,154,13304813) and 101*C == D(z)
assert 742**2+171**2+31*(77**2+154**2) == 400*a
assert 2*(742*77-171*154) == 400*b
P,Q = gmul((742,171),(742,171)), gmul((77,-154),(77,-154))
xy = clear(P[0]-31*Q[0],P[1]-31*Q[1],400,C)
assert xy == (-3587,662)
assert 106563**2+45631**2 == t(z)+10 == 1010*C
for y in range(isqrt(4*C//31)+1):
    r = 4*C-31*y*y
    x = isqrt(r)
    assert x*x != r or (x-y) % 2
assert 1520**2-31*273**2 == 1
assert all(isqrt(1+31*b*b)**2 != 1+31*b*b for b in range(1,273))

p = 302851
assert inert(p)
q = p*p
assert D(pell(2*R,q)[1])*pow(101,-1,q) % q == 231654*p
print("positive quotient:", xy, "negative frozen quotient:", p, "valuation 1")

rows = (
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
assigned = {(c,e) for c,e,p in rows}
assert len(forms) == 47 and len(assigned) == 24 and assigned <= forms

for c,e,p in rows:
    q = p*p
    assert inert(p) and pell(M,q) == one
    r = (c*t(pell(2*R,q)[1])+e) % q
    assert r and r % p == 0
    if (c,e) == (2,73):
        assert r == 4017*4259

fixed = (3,7,11,19,23,31)
for p in fixed:
    assert inert(p) and pell(R,p*p) == pell(M,p*p) == one
assert pell(2*R,4) == pell(2*M,4) == one
assert 500*4**4 % 64 == 180*4**2 % 64 == 0
assert pell(2*R,81) == (1,54) and pell(2*M,81) == one
assert (2*t(54)-27) % 81 == 54 and vp(-27,3) == 3
for c,e in forms-assigned-{(2,-27)}:
    j = vp(e,2)
    assert (j <= 4 and e//2**j % 4 == 3) or any(vp(e,p) == 1 for p in fixed)
print("all 47 frozen gates verified, including e=73")
