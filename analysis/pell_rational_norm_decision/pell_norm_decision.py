from math import isqrt
import sympy as sp

s = sp.Symbol("s")

def rational_norm(q):
    q = sp.Rational(q)
    if q <= 0:
        return q == 0
    n = int(q.p*q.q)  # numerator and denominator have the same parity effect
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if p % 4 == 3 and e % 2:
            return False
        p += 1
    return n % 4 != 3

def torus(D, n, s):
    assert D != 0 and isinstance(n, int) and n >= 1
    a,b = 1,0
    x,y = 1+D*s*s,2*s
    m = n
    while m:
        if m & 1:
            a,b = sp.expand(a*x+D*b*y),sp.expand(a*y+b*x)
        x,y = sp.expand(x*x+D*y*y),sp.expand(2*x*y)
        m //= 2
    return b,(1-D*s*s)**n

def obstruction(D, n, o, A=500, B=180):
    D,o,A,B = map(sp.Rational,(D,o,A,B))
    if A == B == o == 0:
        return True,[]
    N,H = torus(D,n,s)
    F = sp.Poly(A*N**4+B*N*N*H*H+o*H**4,s,domain=sp.QQ_I)
    _,factors = F.factor_list()
    factor_map = {tuple(f.monic().all_coeffs()):e for f,e in factors}
    bad = []
    for f,e in factors:
        key = tuple(f.monic().all_coeffs())
        dual = tuple(sp.conjugate(c) for c in key)
        assert factor_map[dual] == e
        if key == dual and e%2:
            bad.append(f.monic())
    q = next(c for c in (o,B,A) if c != 0)
    return rational_norm(q),bad

def yes(D,n,o,A=500,B=180):
    q,bad = obstruction(D,n,o,A,B)
    return q and not bad

for D,n,want in [
    (75,1,[0,5,8,17,18,26,29]),
    (250,1,[0,1,5,16,17,18,26,29]),
    (250,2,[0,1,5,13,16,17,18,26,29]),
]:
    got = [o for o in range(45) if yes(D,n,o)]
    assert got == want
    print(D,n,got)

assert yes(75,1,72)
assert obstruction(75,1,3,3,6) == (False,[])  # scalar alone fails
assert yes(75,1,1,300,79)  # ramification: (1+75*Z^2)*(1+4*Z^2)
assert yes(75,1,0,0,0)

# Independent odd valuations at the rational specialization s=1.
for D,n,o,p,v in [(75,1,1,3,6),(250,1,13,7,28),
                   (250,2,8,31,589),(250,2,9,7,42)]:
    N,H = torus(D,n,1)
    q = p*p
    z = int(N)*pow(int(H),-1,q)%q
    assert (500*z**4+180*z*z+o)%q == v != 0 and v%p == 0

z,v = sp.symbols("z v")
assert sp.expand((10*z*z+1)*(50*z*z+13)) == 500*z**4+180*z*z+13
assert sp.rem((1-v/4)**2+(1+v)/2,v*v+24,v) == 0
assert 1-sp.Rational(250,10) == -24
assert 1-250*sp.Rational(13,50) == -64
assert isqrt(24)**2 != 24

# Literal frozen progression and all 47 negative gates.
R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499,2496966)
assert beta[0]**2-250*beta[1]**2 == 1
assert beta[0]%25 == 24 and beta[1]%2 == 0
assert 0 < R < M and R%2 == M%2 == 0

def power(m,q):
    def mul(a,b):
        y,w = a
        x,v = b
        return (y*x+250*w*v)%q,(y*v+x*w)%q
    a,b = (1,0),beta
    while m:
        if m & 1:
            a = mul(a,b)
        b = mul(b,b)
        m //= 2
    return a

def val(a,p):
    assert a != 0
    e = 0
    while a%p == 0:
        a //= p
        e += 1
    return e

def tmod(q):
    y,w = power(R,q)
    z = 2*y*w%q
    return (500*z**4+180*z*z)%q

P = [3,7,11,19,23,31]
for p in P:
    assert power(R,p*p) == power(M,p*p) == (1,0)
rows = [
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
]
covered = set()
for c,h,p in rows:
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    q = p*p
    assert power(M,q) == (1,0)
    assert val((c*tmod(q)+h)%q,p) == 1
    covered.add((c,h))

forms = {(1,h) for h in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,h) for h in range(-31,90,4)}
assert len(forms) == 47 and len(covered) == 24 and covered <= forms
# w is even and the six guards give w=0 mod p^2. Thus 64 and each p^4 divide t.
for c,h in forms-covered:
    a = val(h,2)
    assert (a+2 <= 6 and (h//2**a)%4 == 3) or any(
        val(h,p) in (1,3) for p in P)
e73 = (2*tmod(4259**2)+73)%4259**2
assert e73 == 4259*4017

y,w = sp.symbols("y w")
rel = y*y-250*w*w-1
U = (-6*y*y+16*y+15)/25
V = (-8*y*y-12*y+20)/25
C,D = 200*w*w+2,-100*w*w+3
z = 2*y*w
assert sp.rem(U*U+V*V-1-10*z*z,rel,y) == 0
assert sp.rem(C*C+D*D-13-50*z*z,rel,y) == 0
assert (-6+16+15)%25 == (-8-12+20)%25 == 0
print("literal frozen t+13: integer coordinates; negatives:",len(forms),"e73:",e73)
