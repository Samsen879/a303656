from fractions import Fraction
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)
one = (1, 0)

def pell(n, modulus):
    def mul(a, b):
        x, y = a
        z, w = b
        return ((x*z + 250*y*w) % modulus, (x*w + y*z) % modulus)
    a, g = one, beta
    while n:
        if n & 1:
            a = mul(a, g)
        g = mul(g, g)
        n //= 2
    return a

def t(z):
    return 500*z**4 + 180*z*z

def inert(p):
    return p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))

def valuation(n, p):
    j = 0
    while n % p == 0:
        n //= p
        j += 1
    return j

def product(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

G = [1250, 0, -360, 0, 376, 0, -32, 0, 16]

def threshold(A, q):
    f = [q*q*g-a for g,a in zip(G, product(A,A))]
    s = isqrt(f[8])
    assert s > 0 and s*s == f[8]
    P = [Fraction(0)]*4 + [Fraction(s)]
    for i in range(3, -1, -1):
        P[i] = (f[i+4]-product(P,P)[i+4])/(2*s)
    E = [a-b for a,b in zip(f, product(P,P))]
    assert any(E) and not any(E[4:])
    D = (2*s)**7
    assert all((D*p).denominator == 1 for p in P)
    assert all((D*D*e).denominator == 1 for e in E)
    P1, E1 = sum(map(abs,P[:4])), sum(map(abs,E))
    return max(1, 2*P1/s, 2*D*E1/s, 1+D*D*E1)

Q = lambda x,y: 2*x*x+x*y+4*y*y
a, b = Q(1,1), Q(-1,0)
V = Q(0,1)-a-b
assert a+b == 9 and 4*a*b-V*V == 31
assert (a-b, V) == (5, -5) and t(0)+10 == 1**2+3**2
A = [113,0,0,0,12]
assert 1 <= threshold(A,5)
assert 5**2*sum(G)-sum(A)**2 == 125**2
assert 9*1300 + 25*(4*2600**4)**2 < 10**30
assert 1+8**14*10**30 < 10**44 < 2**147

p = 109891
assert inert(p)
assert (t(pell(2,p*p)[1])+10) % (p*p) == 93654*p
assert (t(pell(2*(R+6721*M),p)[1])+10) % p == 9414
assert beta[0]**2-250*beta[1]**2 == 1
assert beta[0]+15*beta[1] > 2**26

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
assert (2*t(54)-27) % 81 == 54 and valuation(-27,3) == 3
for c,e in forms-assigned-{(2,-27)}:
    j = valuation(e,2)
    assert (j <= 4 and e//2**j % 4 == 3) or any(
        valuation(e,p) == 1 for p in fixed
    )
print("half-trace controls passed; all 47 frozen negatives verified")
