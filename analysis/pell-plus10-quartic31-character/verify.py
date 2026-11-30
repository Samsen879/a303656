from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)
one = (1, 0)

def power(a, n, d, q):
    def mul(a, b):
        x, y = a
        u, v = b
        return ((x*u+d*y*v) % q, (x*v+y*u) % q)
    r = one
    while n:
        if n & 1:
            r = mul(r, a)
        a = mul(a, a)
        n //= 2
    return r

def pell(n, q):
    return power(beta, n, 250, q)

def t(z):
    return 500*z**4 + 180*z*z

def hd(z):
    h = 9 + 50*z*z
    return h, (h*h-31)//50

def jacobi(a, n):
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0

def recover(h, d):
    odd, depth = d-1, 0
    while odd % 2 == 0:
        odd //= 2
        depth += 1
    r = pow(h, odd, d)
    for j in range(depth):
        if r*r % d == d-1:
            a, b = d, r
            while b*b > d:
                a, b = b, a % b
            c = isqrt(d-b*b)
            if b*b+c*c == d:
                return j, r, b, c
        r = r*r % d
    return None

def inert(p):
    return p % 4 == 3 and all(p % k for k in range(2,isqrt(p)+1))

def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

y, z = beta
assert y*y-250*z*z == 1
h, d = hd(z)
j, r, a, b = recover(h,d)
assert (j,r) == (1,1213055080304626520564873937)
assert (a+3*b,3*a-b) == (53193779594459,128868272936097)
assert (a+3*b)**2+(3*a-b)**2 == t(z)+10
assert power((a,b),240,-1,31) == (jacobi(2*h,d)%31,0)

h, d = hd(186)
assert jacobi(2*h,d) == 1 and inert(139) and valuation(d,139) == 1
assert 61**2+816**2 == 669577 and d % 669577 == 0
assert jacobi(2*h,669577) == -1
assert power((61,816),240,-1,31) == (30,0)

assert pell(2*R,31) == pell(2*M,31) == one
assert pell(2*(R+6721*M),31) == one
assert pell(2*R,4) == pell(2*M,4) == one
assert t(4) % 64 == 0 and 500*4**4 % 64 == 180*4**2 % 64 == 0
assert pell(2*R,81) == (1,54) and pell(2*M,81) == one
assert (2*t(54)-27) % 81 == 54 and valuation(-27,3) == 3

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
for c,e in forms-assigned-{(2,-27)}:
    j = valuation(e,2)
    assert (j <= 4 and e//2**j % 4 == 3) or any(
        valuation(e,p) == 1 for p in fixed
    )

print("coordinate recovery, quartic character, and all 47 negatives verified")
