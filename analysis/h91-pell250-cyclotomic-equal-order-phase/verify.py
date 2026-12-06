from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)
one = (1, 0)

def mul(a, b, q):
    x, y = a
    z, w = b
    return (x*z+250*y*w) % q, (x*w+y*z) % q

def pw(a, n, q):
    b = one
    while n:
        if n & 1:
            b = mul(b,a,q)
        a = mul(a,a,q)
        n //= 2
    return b

def target(p):
    c = 55*pow(250,-1,p) % p
    d = pow(c,(p+1)//4,p)
    assert d*d % p == c
    return (-89 % p,12*d % p), d

C0 = M//gcd(R,M)
for p,H,ps,J,tr in (
    (443,221,(13,17),1,(354,337)),
    (31771,7943,(13,47),13,(23316,15470)),
):
    assert p % 8 == 3 and pow(-11,(p-1)//2,p) == 1
    assert all(p % d for d in range(2,isqrt(p)+1))
    assert all(M % ell == 0 and R % ell != 0 for ell in ps)
    a = pw(beta,4,p)
    b,_ = target(p)
    for z in (a,b):
        assert pw(z,H,p) == one
        assert all(pw(z,H//ell,p) != one for ell in ps)
    assert H//gcd(H,C0) == J
    assert (pw(b,J,p)[0],pw(a,R*J,p)[0]) == tr
    assert tr[0] != tr[1]
    print(p,H,J,tr)
assert M % 7943 != 0

p,q = 443,443**2
_,d = target(p)
c = 55*pow(250,-1,q) % q
d += p*(-((d*d-c)//p)*pow(2*d,-1,p) % p)
assert d*d % q == c and M % p == 0 and R % p != 0
assert pw(pw(beta,4,q),221,q) == (1,167454)
assert pw((-89 % q,12*d % q),221,q) == (1,61134)

x,y = 3,531
for j in range(5,14,2):
    x,y = y,178*y-x
assert y == 3*31623116088433

q = 4259**2
assert pw(beta,M,q) == one
Z = pw(beta,2*R,q)[1]
assert (2*(500*Z**4+180*Z*Z)+73) % q == 4259*4017
