from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
I = (1, 0)

def mul(a, b, d):
    x, y = a
    u, v = b
    return x*u + d*y*v, x*v + y*u

def pell(n, q):
    a, g = I, (39480499, 2496966)
    while n:
        if n & 1:
            a = tuple(x % q for x in mul(a, g, 250))
        g = tuple(x % q for x in mul(g, g, 250))
        n //= 2
    return a

def T(z):
    return 500*z**4 + 180*z*z

def N(k, q):
    return (T(pell(2*(R+M*k), q)[1]) + 2) % q

def norm(a):
    return sum(x*x for x in a)

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

def join(k, L, j, H):
    assert gcd(L, H) == 1
    return k + L*((j-k)*pow(L, -1, H) % H), L*H

# Prime, tame period, index, N(index)/p mod p, donor, extracted pair.
blocks = [
    (7342297, 3671149, 1875822, 6918267, (2424,1211), (2424,1211)),
    (4909, 491, 109, 4381, (3836,2128), (70,3)),
    (140015737, 70007869, 40719380, 1828440, (10584,5291), (10584,5291)),
]
assert [norm(row[4]) for row in blocks] == [T(11)+17, T(14), T(23)+17]
assert mul((70,3), (56,28), -1) == blocks[1][4]
assert pell(R, 16) == pell(M, 16) == I
assert 39480499**2 - 250*2496966**2 == 1

k, L, pair = 0, 1, I
for p, h, j, v, (a,b), (x,y) in blocks:
    assert prime(p) and p % 4 == 1 and norm((x,y)) == p
    r = a*pow(b, -1, p) % p
    assert (r*r+1) % p == (x-r*y) % p == 0
    H = h*p
    assert 0 < v < p and N(j, p*p) == p*v
    assert pell(2*M*H, p*p) == I
    k, L = join(k, L, j, H)
    pair = mul(pair, (x,y), -1)

for p, h, j, v in [(1319,659,660370,761), (73,37,23,31)]:
    H = h*p*p
    assert prime(p) and 0 < v < p and N(j, p**3) == v*p*p
    assert pell(2*M*H, p**3) == I
    k, L = join(k, L, j, H)

assert N(k, 16) == 2
assert N(k, 1319**3) == 761*1319**2
assert N(k, 73**3) == 31*73**2
C = prod(row[0] for row in blocks)
assert C == norm(pair) == 5046634250198207101
root = pair[0]*pow(pair[1], -1, C) % C
assert (root*root+1) % C == 0
assert all((root*b-a) % p == 0 for p,_,_,_,(a,b),_ in blocks)

bad = k + L//1319**2
assert L % (659*1319**2) == 0
assert N(bad, 1319**2) == 1104*1319 and 1319 % 4 == 3
assert all(N(j,p*p) == p*v for p,_,_,v,_,_ in blocks for j in (k,bad))
assert N(bad, 73**3) == 31*73**2

# The original 47 gates hold for every original index.
forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
rows = (
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
fixed = (3,7,11,19,23,31)

def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

assigned = {(c,e) for c,e,_ in rows}
assert len(forms) == 47 and len(assigned) == 24 and assigned <= forms
assert all(pell(R,p*p) == pell(M,p*p) == I for p in fixed)
for c,e,p in rows:
    assert prime(p) and p % 4 == 3 and pell(M,p*p) == I
    v = (c*(N(0,p*p)-2)+e) % (p*p)
    assert v and v % p == 0
    if e == 73:
        assert v == 4017*4259
for c,e in forms-assigned:
    v = vp(e, 2)
    assert (v <= 4 and e//2**v % 4 == 3) or any(vp(e,p) in (1,3) for p in fixed)

p = 4259
W = N(k,p)*pow(2*(73*1319)**2*C, -1, p) % p
assert W == 2493 and pow(W,(p-1)//2,p) == p-1
print(k, L)
print(C, pair, root, W)
print(bad, "all 47 gates verified")
