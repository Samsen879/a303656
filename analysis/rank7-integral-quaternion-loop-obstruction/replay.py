from itertools import product
from math import gcd, isqrt
from random import Random

H = list(product((1,), (1, -1), (1, -1)))

def dot(v, w):
    return sum(a*b for a, b in zip(v, w))

def reflect(v, h):
    t, r = divmod(dot(v, h), 3)
    assert r == 0
    return tuple(a-2*t*b for a, b in zip(v, h))

def path(v, limit, stop_at_return=False):
    w, prev, out = v, None, []
    for _ in range(limit):
        opts = [h for h in H if h != prev and dot(w, h) % 3 == 0]
        assert len(opts) == (2 if prev is None else 1)
        prev = opts[0]
        out.append(prev)
        w = reflect(w, prev)
        if stop_at_return and w == v:
            return out
    assert not stop_at_return
    return out

def quat(word):
    a, x, y, z = 1, 0, 0, 0
    for u, v, w in word:
        a, x, y, z = (-u*x-v*y-w*z, a*u+v*z-w*y,
                      a*v+w*x-u*z, a*w+u*y-v*x)
    return a, (x, y, z)

def certificate(v, word):
    D, L = dot(v, v), len(word)
    assert gcd(*v) == 1 and D % 12 == 5 and L > 0 and L % 2 == 0
    assert all(h != j for h, j in zip(word, word[1:]))
    w = v
    for h in word:
        w = reflect(w, h)
    assert w == v
    a, u = quat(word)
    i = next(i for i in range(3) if v[i])
    b, r = divmod(u[i], v[i])
    assert r == 0 and u == tuple(b*x for x in v)
    assert a % 2 and a % 3 and b % 3 and b % 4 == 0
    assert a*a + D*b*b == 3**L
    S = 3**(L//2)
    A, B = (S-a)//2, (S+a)//2
    assert min(A, B) > 0 and gcd(A, B) == 1
    assert A*B == D*(b//2)**2
    U, V = (gcd(D, pow(t, D.bit_length(), D)) for t in (A, B))
    assert U*V == D and gcd(U, V) == 1
    for t, d in ((A, U), (B, V)):
        assert t % d == 0 and isqrt(t//d)**2 == t//d
    assert U % 4 == V % 4 == S % 4
    return L, U, V

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, r = divmod(N, 441*39929)
assert r == 0 and C.bit_length() == 832 and C % 24 == 17
T = C - 2370**2
r = pow(2, (T-1)//4, T)
assert r*r % T == T-1
a, b = T, r
while b*b > T:
    a, b = b, a % b
c = isqrt(T-b*b)
w = tuple(sorted((b, c, 2370), key=lambda x: x % 3 == 0))
assert dot(w, w) == C and gcd(*w) == 1
assert w[0] % 3 and w[1] % 3 and w[2] % 3 == 0
assert 3**527 < 1+16*C <= 3**528
print("literal", C.bit_length(), C % 24, 528, 530)

def crt(r, m, s, n):
    assert gcd(m, n) == 1
    return r if n == 1 else r+m*((s-r)*pow(m, -1, n) % n)

M = 3**80
x0, y0, z0 = (a % M for a in w)
t, p = 0, 1
while p < M:
    t = next(u for u in (t, t+p, t+2*p)
             if (2*y0*u-z0*(1-u*u)) % (3*p) == 0)
    p *= 3
t = crt(t, M, 0, 8)
s = crt(y0*pow(1-t*t, -1, M) % M, M, 1, 8)

def finish(x, m, y, z):
    g = gcd(y, z)
    x = crt(x, m, 1, g)
    base = 3*2**414
    x = base+(x-base) % (m*g)
    v = (x, y, z)
    D = dot(v, v)
    assert gcd(*v) == 1 and D.bit_length() == 832 and D % 24 == 17
    assert tuple(a % M for a in v) == (x0, y0, z0)
    assert path(v, 80) == path(w, 80)
    return v, D

v, Dp = finish(crt(x0, M, 0, 8), 8*M, s*(1-t*t), 2*s*t)
assert Dp == v[0]**2 + (s*(1+t*t))**2
x, y, z = [crt(crt(a, M, b, 8), 8*M, c, 49)
           for a, b, c in zip((x0, y0, z0), (0, 1, 0), (1, 2, 10))]
_, Dn = finish(x, 8*49*M, y, z)
assert Dn % 49 == 7 and Dp != Dn
print("shared-prefix", Dp.bit_length(), Dn.bit_length(), Dn % 49, 80)

for v in ((2, 2, 27), (1, 4, 12), (8, 23, 0)):
    print(dot(v, v), certificate(v, path(v, 100, True)))
assert 161 % 49 == 14 and 593 == 8**2+23**2

# Same-scale full-loop controls. The replay uses two fixed seeds.
for seed, n, mirror in ((46, 264, True), (1526, 530, False)):
    rng, word = Random(seed), []
    for _ in range(n):
        word.append(rng.choice([h for h in H if not word or h != word[-1]]))
    if mirror:
        word += [(x, y, -z) for x, y, z in reversed(word)]
    _, u = quat(word)
    v = tuple(x//gcd(*u) for x in u)
    D = dot(v, v)
    assert D.bit_length() == 832 and D % 24 == 17
    L, U, V = certificate(v, word)
    if mirror:
        assert D == v[0]**2+v[1]**2
    else:
        assert U % 4 == V % 4 == 3
    print("loop", L, U.bit_length(), V.bit_length(), U % 4, V % 4)
