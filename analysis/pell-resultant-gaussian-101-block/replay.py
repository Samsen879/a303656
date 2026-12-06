from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)
one = (1, 0)

def pell(n, q):
    def mul(a, b):
        x, y = a
        u, v = b
        return ((x*u+250*y*v) % q, (x*v+y*u) % q)
    a, b = one, beta
    while n:
        if n & 1:
            a = mul(a, b)
        b = mul(b, b)
        n //= 2
    return a

def F(z):
    return 50*z**4 + 18*z*z + 1

def H(z):
    return 9 + 50*z*z

def t(z):
    return 10*F(z)-10

def extract(n, bound, probe):
    y, z = pell(n, bound)
    p, q = probe(y, z)
    return gcd(gcd(F(z), bound), p*p+q*q)

def gaussian_pair(c, r):
    assert r*r % c == c-1
    a, b = (c, 0), (r, 1)
    while b != (0, 0):
        x, y = a
        u, v = b
        norm = u*u + v*v
        s = (2*(x*u+y*v)+norm)//(2*norm)
        t = (2*(y*u-x*v)+norm)//(2*norm)
        a, b = b, (x-s*u+t*v, y-s*v-t*u)
    assert a[0]**2+a[1]**2 == c
    return a

def inert(p):
    return p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))

def v(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

assert beta[0]**2-250*beta[1]**2 == 1
assert pell(2*R, 101**2) == (9116,1082)
assert pell(2*M, 101**2) == (1,5050)
assert 50*1082**4 % (101**2) + 18*1082**2 % (101**2) + 1 \
       in (97*101, 97*101+101**2)
assert 50*26*(200*72**3+36*72) % 101 == 2

n = 2*(R+6721*M)
y, z = pell(n, 101**2)
s = 254
assert s*s*F(z)-(s*z*z+1)*(50*s*z*z+18*s-50) == 59994
assert extract(n,59994,lambda y,z: (y,2*z)) == 101
assert F(z) % (101**2) == 505
r = y*pow(2*z,-1,101) % 101
assert r == 10 and gaussian_pair(101,r) == (10,1)
print("k=6721: block=101, root=10, D/101 mod 101=5")

z = beta[1]
D = F(z)
assert v(D-1,2) == 3
r = pow(H(z),2*((D-1)//8),D)
assert r*r % D == D-1
assert extract(1,r*r+1,lambda y,z: (r,1)) == D
x, y = gaussian_pair(D,r)
a, b = sorted((abs(x+3*y),abs(3*x-y)))
assert (a,b) == (34765940086091,135010886105553)
assert a*a+b*b == t(z)+10
print("unprotected Pell positive:", a, b)

p, a = 302851, 191162
assert inert(p)
assert H(pell(2*R,p)[1]) % p == a
assert extract(2*R,(a*a-31)**2,lambda y,z: (H(z)-a,0)) == p
assert F(pell(2*R,p*p)[1]) % (p*p) == 77527*p
print("k=0: odd inert block=302851, D/p mod p=77527")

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
    residue = (c*t(pell(2*R,q)[1])+e) % q
    assert residue and residue % p == 0
    if (c,e) == (2,73):
        assert residue == 4017*4259

fixed = (3,7,11,19,23,31)
for p in fixed:
    assert inert(p) and pell(R,p*p) == pell(M,p*p) == one
assert pell(2*R,4) == pell(2*M,4) == one
assert 500*4**4 % 64 == 180*4**2 % 64 == 0
assert pell(2*R,81) == (1,54) and pell(2*M,81) == one
assert (2*t(54)-27) % 81 == 54 and v(-27,3) == 3
for c,e in forms-assigned-{(2,-27)}:
    j = v(e,2)
    assert (j <= 4 and e//2**j % 4 == 3) or any(v(e,p) == 1 for p in fixed)
print("all 47 frozen negative gates verified")
