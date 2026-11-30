from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def mul(a, b, p, D):
    x, y = a
    z, w = b
    return (x*z+D*y*w) % p, (x*w+y*z) % p

def pw(a, n, p, D):
    b = (1, 0)
    while n:
        if n & 1:
            b = mul(a, b, p, D)
        a = mul(a, a, p, D)
        n //= 2
    return b

def X(k, p):
    z = pw(beta, 2*(R+M*k), p, 250)[1]
    return (50*z*z+9) % p

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

def crt(a, p, b, q):
    return a+p*((b-a)*pow(p, -1, q) % q)

assert pw(beta, 2*M*157, 313, 250) == (1, 0)
assert [k for k in range(157) if not X(k, 313)] == [87, 138]

data = (
    (1523, 761, [178, 277], [16258, 41272, 87693, 89314]),
    (10937, 1823, [904, 1293], [51948, 95700, 167186, 210938]),
)
for p, L, classes, joined in data:
    assert prime(p) and prime(L)
    assert pow(-14, (p-1)//2, p) == p-1
    step = pw(beta, 2*M, p, 250)
    assert step != (1, 0) and pw(step, L, p, 250) == (1, 0)
    assert [k for k in range(L) if not X(k, p)] == classes
    assert sorted(crt(k, L, b, 157)
                  for k in classes for b in (87, 138)) == joined
    print(p, L, classes, 157*L, joined)

assert 1523 % 8 == 3
p = 10937
assert pw((15, 4), 1823, p, 14) == (1, 0)
ratio = tuple(a*pow(11, -1, p) % p for a in (39, 10))
assert pw(ratio, 1823, p, 14) == (5468, 203)

assert pw(beta, R, 28, 250) == pw(beta, M, 28, 250) == (1, 0)
q = 4259**2
assert pw(beta, M, q, 250) == (1, 0)
z = pw(beta, 2*R, q, 250)[1]
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017

