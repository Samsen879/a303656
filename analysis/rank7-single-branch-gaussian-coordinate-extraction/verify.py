from math import gcd
from hashlib import sha256

def branch(g, dg, t, q, n):
    u, rem = divmod(g(t), n)
    assert rem == 0 and n > 1 and n % 2 and q > 0
    assert gcd(n, u*dg(t)) == 1
    m = gcd(q, pow(n, q.bit_length(), q))
    H = n*m*m
    M = n*H
    r = t % M
    precision = 1
    while g(r) % M:
        r = (r-g(r)*pow(dg(r), -1, M)) % M
        precision *= 2
        assert precision <= 4*(q.bit_length()+1)
    assert r % n == t % n
    target = q*q*(t-r) % M
    unit, rem = divmod(target, H)
    assert rem == 0 and gcd(unit, n) == 1
    return n, m, H, M, r, target

def norm(z):
    a, b = z
    return a*a+b*b

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c

def conj(z):
    return z[0], -z[1]

def gdiv(z, w, exact=False):
    a, b = mul(z, conj(w))
    d = norm(w)
    if exact:
        assert a % d == b % d == 0
        return a//d, b//d
    return (2*a+d)//(2*d), (2*b+d)//(2*d)

def ggcd(z, w):
    while w != (0, 0):
        a, b = mul(gdiv(z, w), w)
        z, w = w, (z[0]-a, z[1]-b)
    return z

def bezout(a, b):
    x, y, u, v = 1, 0, 0, 1
    while b:
        q, r = divmod(a, b)
        a, b = b, r
        x, y, u, v = u, v, x-q*u, y-q*v
    return a, x, y

def complete(data, seed):
    n, m, H, M, r, target = data
    x, y = (v % H for v in seed)
    k, rem = divmod(target-x*x-y*y, H)
    if rem:
        return None
    d, a, b = bezout(2*x, 2*y)
    g, e, _ = bezout(d, n)
    if k % g:
        return None
    step = (k//g*e) % n
    return (x+H*a*step) % M, (y+H*b*step) % M

def recover(data, z):
    n, m, H, M, r, target = data
    if norm(z) % M != target:
        return None
    w = ggcd(z, (H, 0))
    assert norm(w) == H
    h = ggcd(w, (m, 0))
    divisor = mul(h, conj(gdiv((m, 0), h, exact=True)))
    result = gdiv(w, divisor, exact=True)
    assert norm(result) == n
    return result

positive = branch(lambda x: x*x+x+777, lambda x: 2*x+1, 7, 85, 833)
n, m, H, M, r, target = positive
assert n == 7**2*17 and m == 17
# Multiply X+28i by the norm-one rotations (15-8i)/17 and (3+4i)/5.
seed = mul(mul((15, -8), (3, 4)), (r, 28))
z = complete(positive, seed)
assert z is not None and complete(positive, (0, 0)) is None
assert any(k % m for k in ggcd(z, (H, 0)))
xy = recover(positive, z)
assert xy == (-28, 7) and norm(xy) == 833

negative = branch(lambda x: x*x+x+63, lambda x: 2*x+1, 7, 85, 119)
n, m, H, M, r, target = negative
assert n == 7*17 and m == 17 and target % 49 == 21
assert all((a*a+b*b-target) % 49 for a in range(49) for b in range(49))
assert complete(negative, (0, 0)) is None

A, t, D = 3**540-3**113+7986363, 5**10, 441*39929
def G(x):
    return x**27-x**20+A
def dG(x):
    return 27*x**26-20*x**19

C, rem = divmod(G(t), D)
assert rem == 0 and gcd(C, D) == 1 and C.bit_length() == 832
n, m, H, M, r, target = branch(G, dG, t, 1, C)
assert M.bit_length() == 1664
assert target//C == D*pow(dG(t), -1, C) % C
digest = sha256(str(target).encode()).hexdigest()
assert digest == "9d188fbcddbca6fec46d12b9e2cecafe6d2e41158945e0dc6fd681b86578c258"
print(xy, negative[-1] % 49, digest)

# Independent small-denominator test with nontrivial shared support.
from math import isqrt
for n in range(3,22,2):
    truth = any(x*x+y*y==n for x in range(isqrt(n)+1) for y in range(isqrt(n)+1))
    for q in (1,3):
        data = branch(lambda x: x+n, lambda x: 1, 0, q, n)
        _, _, H, M, _, T = data
        # Enumerate low-precision seeds, then use only the linear lift.
        chosen = next((z for x in range(H) for y in range(H)
                       if (z:=complete(data,(x,y))) is not None), None)
        assert (chosen is not None)==truth
        if chosen is not None:
            assert norm(recover(data,chosen))==n
