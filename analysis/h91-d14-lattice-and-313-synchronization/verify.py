from math import gcd, isqrt, prod

def char(a, p):
    v = pow(a, (p-1)//2, p)
    return -1 if v == p-1 else v

def eligible(p):
    return p % 8 == 1 and char(11, p) == 1

def dot(a, b):
    return a[0]*b[0]+14*a[1]*b[1]

def reduced(A, r):
    a, b = (A, 0), (r, 1)
    while True:
        if dot(b, b) < dot(a, a):
            a, b = b, a
        n, c = dot(a, a), dot(a, b)
        if 2*abs(c) <= n:
            return a, b
        q = (2*c+n)//(2*n)
        b = (b[0]-q*a[0], b[1]-q*a[1])

def lift(p, e, r):
    q = p
    for _ in range(e-1):
        assert (r*r+14) % q == 0
        r += q*(-((r*r+14)//q)*pow(2*r, -1, p) % p)
        q *= p
    assert (r*r+14) % q == 0
    return r, q

# facts contains certified (prime, exponent, one root mod prime).
def rows(facts):
    out = [(1, 1, 0)]
    for p, e, r in facts:
        opts = [(p**e, 1, 0)] if eligible(p) else []
        if char(-14, p) == 1:
            for j in range(e if eligible(p) else 1):
                a, q = lift(p, e-j, r)
                opts.extend((p**j, q, z) for z in (a, -a))
        out = [(g*h, A*q, (x+A*((y-x)*pow(A, -1, q) % q)) % (A*q))
               for g, A, x in out for h, q, y in opts]
    return out

def cover(facts):
    pairs = set()
    for g, A, r in rows(facts):
        a, b = reduced(A, r)
        for i in range(-2, 3):
            for j in range(-2, 3):
                if i*i+j*j > 4:
                    continue
                x = abs(i*a[0]+j*b[0])
                w = abs(i*a[1]+j*b[1])
                if x % 2 or not x*w or x*x+14*w*w != 2*A:
                    continue
                v = x//2
                if v % 2 and w % 2 and gcd(v, w) == 1:
                    pairs.add((g, v, w))
    return pairs

def hits(facts):
    out = set()
    for g, v, w in cover(facts):
        K = g*v*w
        h = isqrt(14*K*K+11)
        if h*h == 14*K*K+11:
            out.add((g, v, w, h, K))
    return out

def fixture(f):
    out = []
    for p, e in f:
        assert all(p % d for d in range(2, isqrt(p)+1))
        # Simple root discovery only for these stated control primes.
        r = next((x for x in range(p) if (x*x+14) % p == 0), 0)
        out.append((p, e, r))
    return out

f = fixture([(3,2), (89,1)])
assert {g for g, A, r in rows(f)} == {89}
assert cover(f) == {(89,1,1)} and not hits(f)
f = fixture([(p,1) for p in (3,5,13,127,599,1129,163411,18440537)])
assert prod(p**e for p, e, r in f) == 50467750592523448044705
assert hits(f) == {(18440537,36991777,1,2552364972874645,682148232464249)}
print(len(rows(f)), len(cover(f)), len(hits(f)))

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = 39480499, 2496966

def mul(a, b, q, D):
    x, y = a
    z, w = b
    return (x*z+D*y*w) % q, (x*w+y*z) % q

def pw(b, n, q, D):
    a = (1, 0)
    while n:
        if n & 1:
            a = mul(a, b, q, D)
        b = mul(b, b, q, D)
        n //= 2
    return a

def X(k, q):
    z = pw(beta, 2*(R+M*k), q, 250)[1]
    return (50*z*z+9) % q

def K(j, e, q):
    return mul((5,e), pw((15,4), j, q, 14), q, 14)[1]

p = 313
assert all(p % d for d in range(2, isqrt(p)+1))
assert eligible(p) and char(-14, p) == -1
assert pw(beta, 2*M*157, p, 250) == pw((15,4), 157, p, 14) == (1,0)
assert [k for k in range(157) if X(k,p) == 0] == [87,138]
assert [j for j in range(157) if K(j,1,p) == 0] == [58]
assert [j for j in range(157) if K(j,-1,p) == 0] == [99]
for f, r, slope, root in (
    (X,87,263,49071), (X,138,50,10343),
    (lambda j,q: K(j,1,q),58,185,41977),
    (lambda j,q: K(j,-1,q),99,185,7164),
):
    a, b = f(r,p*p), f(r+157,p*p)
    assert a % p == b % p == 0 and (b-a)//p % p == slope
    assert root == r+157*(-(a//p)*pow(slope,-1,p) % p)
    assert f(root,p*p) == 0

q = 4259**2
assert pw(beta, M, q, 250) == (1,0)
y, w = pw(beta, R, q, 250)
z = 2*y*w % q
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017

