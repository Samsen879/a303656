p = 79
R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
Q = p**16

def root(d, a):
    for _ in range(4):
        a = (a + d*pow(a, -1, Q))*pow(2, -1, Q) % Q
    assert a*a % Q == d
    return a

def log(u):
    assert u % p == 1
    return sum((-1)**(i+1)*pow(u-1, i, Q)*pow(i, -1, Q)
               for i in range(1, 16)) % Q

def val(a):
    assert a
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v

lam = pow(39480499 + 2496966*root(250, 31), 4, Q)
alpha = (-149 + 10*root(222, 8)) % Q
g = pow(lam, M, Q)
eta = alpha*pow(pow(lam, R, Q), -1, Q) % Q
assert pow(lam, R, p) == alpha % p == 10
assert pow(lam, 39, p) == 1
assert all(pow(lam, d, p) != 1 for d in (1, 3, 13))
assert R % 2 == M % 2 == 0 and M % p == 43
assert g % p**2 == 1 + 54*p
K = (log(eta)//p)*pow(log(g)//p, -1, Q//p) % (Q//p)
assert K == 22850469622779131166022782986 and K % p == 47
assert pow(g, K, Q) == eta

def A(k):
    X = pow(lam, R+M*k, Q)
    return (X + pow(X, -1, Q) + 298)*pow(300, -1, Q) % Q

assert val(A(0)) == 1
for h, expected in [(5, 475615042029447126),
                    (6, 12688924378529865643018),
                    (7, 316926446537731234617742133)]:
    step = p**(2*h-1)
    k = (K + step*(54*pow(13, -1, p) % p)) % (p*step)
    assert k == expected and val(k-K) == 2*h-1
    assert val(A(k)) == 2*h and A(k)//p**(2*h) % p == 54
    print(h, k, val(A(k)))

# C=(-35,-15;17,-34). Mod 79, F=C^T*C for every h >= 1.
x, y = 2, 45
f, g, j = 1514, -53, 1381
assert (x*x + y*y) % p == 54
assert (f*x*x + 2*g*x*y + j*y*y + 4) % p == 0
assert 4*(x*(g*x+j*y)-y*(f*x+g*y)) % p == 29

L, Q0 = 1209556, 4259**2
assert R % L == 40 and M % L == 0

def mul(a, b):
    return ((a[0]*b[0]+250*a[1]*b[1]) % Q0,
            (a[0]*b[1]+a[1]*b[0]) % Q0)

def pell(n):
    a, b = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, b)
        b = mul(b, b)
        n //= 2
    return a

assert pell(L) == (1, 0)
_, Z = pell(80)
assert (2*(500*Z**4 + 180*Z**2) + 73) % Q0 == 4259*4017
assert 19*240**6*79*8*50*5 < 10**21
