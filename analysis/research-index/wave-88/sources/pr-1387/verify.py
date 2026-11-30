from math import gcd, isqrt, lcm
from hashlib import sha256

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)
one = (1, 0)

def mul(a, b, p):
    x, y = a
    z, w = b
    return (x*z+250*y*w) % p, (x*w+y*z) % p

def pw(a, n, p):
    b = one
    while n:
        if n & 1:
            b = mul(b, a, p)
        a = mul(a, a, p)
        n //= 2
    return b

def factors(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n

def val(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def setup(p):
    a = pw(beta, 4, p)
    O = p-1 if pow(250,(p-1)//2,p) == 1 else p+1
    assert pw(a,O,p) == one
    for q in list(factors(O)):
        while O % q == 0 and pw(a,O//q,p) == one:
            O //= q
    assert O % 2
    return a, O

def cycle(a, p, O, k0, stride):
    s = pw(a, (R+M*k0) % O, p)
    step = pw(a, (M*stride) % O, p)
    hits = []
    for j in range(O//gcd(O,M*stride)):
        if s[0] == -89 % p:
            hits.append(j)
        s = mul(s,step,p)
    return hits

def crt_zero(Q):
    g = gcd(M,Q)
    assert R % g == 0
    L = Q//g
    k0 = (-R//g * pow(M//g,-1,L)) % L
    assert (R+M*k0) % Q == 0
    return k0,L

for p,O,L,roots in (
    (1307,653,653,[332,437]),
    (1523,761,761,[178,277]),
    (10267,1711,59,[49]),
):
    assert all(p % d for d in range(2,isqrt(p)+1))
    a,n = setup(p)
    assert n == O and O//gcd(O,M) == L
    assert cycle(a,p,O,0,1) == roots
    print(p,O,L,roots)
assert crt_zero(653*761*59) == (21870987,29319047)

N = 500000
sieve = bytearray(b'\1')*(N+1)
sieve[:2] = b'\0\0'
for p in range(2,isqrt(N)+1):
    if sieve[p]:
        sieve[p*p::p] = b'\0'*((N-p*p)//p+1)

checked, equal, steps, Q = 0, 0, 0, 1
for p in range(19,N+1,8):
    if not sieve[p] or pow(-11,(p-1)//2,p) != 1:
        continue
    checked += 1
    a,O = setup(p)
    H,T = 1,1
    for ell in factors(O):
        r,m,e = val(R,ell),val(M,ell),val(O,ell)
        if r < m:
            H *= ell**max(0,e-r)
        else:
            T *= ell**e
    Q = lcm(Q,T)
    c = 55*pow(250,-1,p) % p
    d = pow(c,(p+1)//4,p)
    assert d and d*d % p == c
    U = (-89 % p,12*d % p)
    assert mul(U,(U[0],-U[1] % p),p) == one
    if pw(U,H,p) != one or any(
        pw(U,H//ell,p) == one for ell in factors(H)):
        continue
    equal += 1
    k0,L = crt_zero(T)
    steps += O//gcd(O,M*L)
    assert not cycle(a,p,O,k0,L)

k0,L = crt_zero(Q)
assert (checked,equal,steps,L.bit_length()) == (5180,70,314,27178)
digest = sha256(f"{k0:x}:{L:x}".encode()).hexdigest()
assert digest == "3c5a8ce4af87b17251fb61dd093a9730197b7dd9a3fbc29859bcbf34f396575d"
print(checked,equal,steps,L.bit_length(),digest)

assert pw(beta,R,11) == pw(beta,M,11) == one
q = 4259**2
assert pw(beta,M,q) == one
z = pw(beta,2*R,q)[1]
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
