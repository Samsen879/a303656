from itertools import product
from math import gcd, isqrt

def anchor(v):
    x, y, z = v
    M = x*x+y*y
    D = M+z*z
    assert M % 2 and gcd(x, y) == gcd(M, z) == 1
    r = x*pow(y, -1, M) % M
    assert (r*r+1) % M == 0
    return D, M, r

def flip(M, r, A):
    B = M//A
    assert A*B == M and min(A, B) > 1 and gcd(A, B) == 1
    s = (r+B*((-2*r)*pow(B, -1, A) % A)) % M
    assert (s*s+1) % M == 0
    assert gcd(M, r+s) == A and gcd(M, r-s) == B
    return s

def sat(D, n):
    return gcd(D, pow(n, D.bit_length(), D))

def sibling(v):
    x, y, z = v
    return x, z, y

def edges(v):
    for h in product((1,), (1, -1), (1, -1)):
        a = sum(x*y for x, y in zip(v, h))
        if a % 3 == 0:
            yield h, tuple(x-2*(a//3)*y for x, y in zip(v, h))

def pair(v, w):
    D, M, _ = anchor(v)
    E, N, _ = anchor(w)
    assert D == E and gcd(M*N, D) == 1
    B = sat(D, v[2]-w[2])
    F = sat(D, v[2]+w[2])
    assert gcd(B, F) == 1
    return gcd(M, N), B, F

def five(v):
    D, M, r = anchor(v)
    A = sat(M, 5)
    if A == 1:
        return 0, 0
    e, q = 0, A
    while q % 5 == 0:
        q //= 5
        e += 1
    assert q == 1 and D % 5 == 4
    s = flip(M, r, A)
    R = 2*v[2]*r % 5
    assert R in (2, 3) and 2*v[2]*s % 5 == (-R) % 5
    return e, R

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 48 == 17
M = C-2370**2
r = pow(2, (M-1)//4, M)
assert (r*r+1) % M == 0
a, b = M, r
while b*b > M:
    a, b = b, a % b
v = (b, isqrt(M-b*b), 2370)
assert anchor(v) == (C, M, (-r) % M)
assert pair(v, sibling(v)) == (1, 1, 1)
print("base", pair(v, sibling(v)))

for h, w in edges(v):
    _, u = next((j, u) for j, u in edges(w) if j != h)
    data = (pair(v, w), pair(w, sibling(w)), pair(w, u))
    donors = tuple(map(five, (w, sibling(w), u)))
    if h == (1, -1, 1):
        assert data == ((1, 1, 1), (5, 1, 1), (1, 1, 1))
        assert donors == ((1, 2), (1, 2), (0, 0))
    else:
        assert h == (1, -1, -1)
        assert data == ((1, 1, 1), (5, 1, 1), (5, 1, 1))
        assert donors == ((1, 3), (2, 3), (1, 3))
    assert 5**(2*(donors[0][0]+donors[1][0])) < 4*C
    print(h, data, donors)

def mul(u, v):
    a, b = u
    c, d = v
    return a*c-b*d, a*d+b*c

def gp(z, n):
    a = (1, 0)
    while n:
        if n & 1:
            a = mul(a, z)
        z = mul(z, z)
        n //= 2
    return a

f = 17**25*41**57
x, z = mul((1, 284), mul(gp((4, 1), 50), gp((5, 4), 114)))
rows = [anchor((x, 12*f, w)) for w in (16*f, z, z+336)]
P, I, N = (row[0] for row in rows)
M, r = rows[0][1:]
assert all(D.bit_length() == 832 and D % 48 == 17 and (m, s) == (M, r)
           for D, m, s in rows)
assert P == x*x+(20*f)**2 and gcd(x, 20*f) == 1
assert I == (49*f)**2+(280*f)**2 and I % 343 == 49
assert N % 49 == 21
assert M % 25 == 15
flip(M, r, 5)
assert sat(I, 336) == 49 and sat(N, 336) == 7
print("same anchor", M.bit_length(), M % 25, I % 343, N % 49,
      sat(I, 336), sat(N, 336))
