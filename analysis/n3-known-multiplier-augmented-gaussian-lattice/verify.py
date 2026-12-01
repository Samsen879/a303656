from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

ONE = (1, 0)

def add(a, b):
    return a[0]+b[0], a[1]+b[1]

def sub(a, b):
    return a[0]-b[0], a[1]-b[1]

def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u

def conj(a):
    return a[0], -a[1]

def norm(a):
    return a[0]**2+a[1]**2

def power(a, e):
    z = ONE
    while e:
        if e & 1:
            z = mul(z, a)
        a = mul(a, a)
        e //= 2
    return z

def divrem(a, m):
    x, y = mul(a, conj(m))
    d = norm(m)
    q = ((2*x+d)//(2*d), (2*y+d)//(2*d))
    return q, sub(a, mul(q, m))

def rem(a, m):
    return divrem(a, m)[1]

def inverse(a, m):
    b, x, y = m, ONE, (0, 0)
    while b != (0, 0):
        q, r = divrem(a, b)
        a, b, x, y = b, r, y, sub(x, mul(q, y))
    assert norm(a) == 1
    return mul(x, conj(a))

def crt(g, X, Y, delta):
    m = conj(g)
    a = rem(mul((X+Y, 0), inverse(g, m)), m)
    b = rem(mul((X, 0), inverse(g, delta)), delta)
    h = rem(mul(sub(b, a), inverse(m, delta)), delta)
    z = rem(add(a, mul(m, h)), mul(m, delta))
    assert rem(sub(mul(g, z), (X+Y, 0)), m) == (0, 0)
    assert rem(sub(mul(g, z), (X, 0)), delta) == (0, 0)
    return a, z

def certify(p, qs):
    F = prod(qs)
    assert (p-1) % F == 0 and F*F > p
    assert pow(2, p-1, p) == 1
    assert all(gcd(pow(2, (p-1)//q, p)-1, p) == 1 for q in qs)

P = 114399845016951322909879911366867541743002035181
q = 426470542843260637225950707197
for p in (3, 5, 7, 37, 41, 1627, 39929, 935593,
          17029, 21031, 547, 659, 3301, 15643):
    assert all(p % d for d in range(2, isqrt(p)+1))
certify(67362697, [935593])
certify(10027833173, [17029, 21031])
certify(37227880075679, [547, 659, 3301, 15643])
certify(q, [10027833173, 37227880075679])
certify(P, [q])

C, tail = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert tail == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
D = 25000**2*49*39929
n = D*C
r, tail = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
assert tail == 0 and r == 3*1627*37*41*67362697*P
L = n+r
assert gcd(C, D) == gcd(n, r) == 1
bases = [(6, 1), (5, 4), (6219, 5356),
         (283877313698863041618659, 183884517521374345318630)]
assert [norm(z) for z in bases] == [37, 41, 67362697, P]

exponents = (58, 12, 7, 2)
kx, ky = 41**12*67362697**7*P**2, 37**58
k = kx*ky
X, Y = (r//37)*kx, 37*ky
assert X*Y == r*k and gcd(X, Y) == gcd(X, D) == gcd(k, D) == 1
assert k.bit_length() == 862 and k % 56 == 17
assert X % 112 == Y % 112 == 109
assert (X+Y)**2 < 4*L*k and 4*L < D*k and k < L

profiles = [
    mul(mul((7, 0), power((1, 1), 6)),
        mul(power((2, 1), j), mul(power((2, -1), 10-j), (173, sign*100))))
    for j in range(11) for sign in (-1, 1)
]
assert all(norm(delta) == D for delta in profiles)
old, new = [], []
for signs in product((1, -1), repeat=4):
    g = ONE
    for (x, y), sign, exponent in zip(bases, signs, exponents):
        g = mul(g, power((x, sign*y), exponent))
    assert norm(g) == k
    for delta in profiles:
        a, z = crt(g, X, Y, delta)
        old.append(norm(a))
        new.append(norm(z))
assert len(new) == 352 and max(old) < L < min(new)
assert isqrt(2*L//k)**2 == 3655744
assert (D*k//L, min(new)//L) == (668563849, 2436688)

_, z = crt((2, 1), 1, 15, (7, 0))
assert 5 < 4*52 < 5*49 and z == (6, 4) and norm(z) == 52
W, V = mul((2, 1), z)
U = 7
assert (U, V, W) == (7, 14, 8)
assert U*U+V*V == 49*5 and W*W-U*U == 3*5
assert gcd(gcd(U, V), W) == 1
print("352 literal profiles rejected; positive control", (U, V, W))
