from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)
one = (1, 0)

links = {
    67796508477719149643: 119390704541,
    119390704541: 351149131,
    4579388174771: 457938817477,
    457938817477: 5451652589,
}

def prime(p):
    assert p >= 2
    if p not in links:
        assert all(p % d for d in range(2, isqrt(p)+1))
        return
    q = links[p]
    prime(q)
    assert q*q > p and (p-1) % q == 0
    assert pow(2,p-1,p) == 1
    assert gcd(pow(2,(p-1)//q,p)-1,p) == 1

def A(j):
    assert j > 0 and j % 2
    if j == 1:
        return 3
    a, b = 3, 531
    for _ in range(5,j+1,2):
        a, b = b, 178*b-a
    return b

def mul(a,b,p):
    x,y = a
    z,w = b
    return (x*z+250*y*w) % p, (x*w+y*z) % p

def pw(a,n,p):
    b = one
    while n:
        if n & 1:
            b = mul(b,a,p)
        a = mul(a,a,p)
        n //= 2
    return b

def val(n,p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

data = [
    (3,3,(3,53,163,1511,4579388174771),
     {163:4, 4579388174771:3}),
    (29,1,(929,505861907,67796508477719149643),
     {505861907:(501874561,205116182),
      67796508477719149643:(45927252442992823997,67793678297661016434)}),
]
for ell,n,ps,expected in data:
    H = ell**n
    for p in ps:
        prime(p)
    assert A(H) == prod(ps)*A(H//ell)
    r,s = val(R,ell),val(M,ell)
    assert r < s
    assert set(expected) == {
        p for p in ps if p not in (2,3,5,11) and p % 8 == 3
    }

    for p,certificate in expected.items():
        assert pow(-11,(p-1)//2,p) == 1
        sign = 1 if pow(250,(p-1)//2,p) == 1 else -1
        N = p-sign
        w = val(N,ell)
        E = N//ell**w
        c = 55*pow(250,-1,p) % p
        d = pow(c,(p+1)//4,p)
        assert d*d % p == c
        u = (-89 % p,12*d % p)
        assert pw(u,H,p) == one and pw(u,H//ell,p) != one

        if isinstance(certificate,int):
            assert w == certificate and w < r+n
            print(H,p,"ambient valuation",w,"<",r+n)
        else:
            G = pw(beta,4*E,p)
            assert pw(G,ell**(r+n),p) == one
            assert pw(G,ell**(r+n-1),p) != one
            J = ell**max(0,r+n-s)
            parts = pw(G,R*J,p)[0], pw(u,E*J,p)[0]
            assert parts == certificate and parts[0] != parts[1]
            print(H,p,"projected mismatch",parts)

q = 4259**2
assert pw(beta,M,q) == one
Z = pw(beta,2*R,q)[1]
assert (2*(500*Z**4+180*Z*Z)+73) % q == 4259*4017
