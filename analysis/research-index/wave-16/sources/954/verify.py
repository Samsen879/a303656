from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)
I = (1, 0)

def pell(n, modulus):
    def mul(a, b):
        x, y = a
        z, w = b
        return ((x*z + 250*y*w) % modulus, (x*w + y*z) % modulus)
    a, g = I, beta
    while n:
        if n & 1:
            a = mul(a, g)
        g = mul(g, g)
        n //= 2
    return a

def t(z):
    return 500*z**4 + 180*z*z

def Q(x, y):
    return x*x + x*y + 8*y*y

def v(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def inert(p):
    return p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))

r, z, j, d = 7481, 2772924, 60395, 829769717365
assert j*d == 16*r**4 - 72*r*r + 31
assert j+d == 40*r*z and j % 10 == d % 10 == 5
x, y = u = (8855, 1567)
b, c = w0 = (2752, 487)
a = Q(*u)
assert x*c-y*b == 1 and a == 2*r*r
V0 = Q(x+b, y+c)-a-Q(*w0)
V = (d-j)//2
ell, remainder = divmod(V-V0, 2*a)
assert remainder == 0
w = (b+ell*x, c+ell*y)
assert w == (16411067, 2904138) and a+Q(*w) == 9+50*z*z
U = a-Q(*w)
assert (U+V) % 10 == (U-V) % 10 == 0
X, Y = (U+V)//10, (U-V)//10
assert (X+3*Y)**2+(3*X-Y)**2 == t(z)+10
assert isqrt(1+250*z*z)**2 != 1+250*z*z

y, z = beta
assert y*y-250*z*z == 1
assert 53193779594459**2+128868272936097**2 == t(z)+10
assert (20*z)**2 < (20*z)**2+25 < (20*z+5)**2

assert beta[0]+15*beta[1] > 2**26
assert pell(2*R, 12) == pell(2*M, 12) == I
assert next(j for j in range(5, 100, 10) if j % 3 and j*j % 16 == 1) == 25
p = 302851
assert inert(p)
assert (t(pell(2*R, p*p)[1])+10) % (p*p) == 169568*p
assert pell(2*(R+6721*M), p) == I

rows = (
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31, 90, 4)}
assigned = {(c,e) for c,e,p in rows}
assert len(forms) == 47 and len(assigned) == 24 and assigned <= forms

fixed = (3,7,11,19,23,31)
for p in fixed:
    assert inert(p) and pell(R,p*p) == pell(M,p*p) == I
assert pell(2*R,4) == pell(2*M,4) == I

for c,e,p in rows:
    q = p*p
    assert inert(p) and pell(M,q) == I
    residue = (c*t(pell(2*R,q)[1])+e) % q
    assert residue and residue % p == 0
    if e == 73:
        assert residue == 4017*4259

for c,e in forms-assigned:
    j = v(e,2)
    assert (j <= 4 and e//2**j % 4 == 3) or any(v(e,p) in (1,3) for p in fixed)
print("both column controls passed; all 47 frozen negatives verified")
