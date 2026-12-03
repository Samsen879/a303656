from fractions import Fraction as F
from itertools import product
from math import isqrt

# Basis (1, omega), with omega^2 = omega - 3.
def mul(z, w):
    a, b = z
    c, e = w
    return a*c-3*b*e, a*e+b*c+b*e

def power(z, k):
    w = (1, 0)
    for _ in range(k):
        w = mul(w, z)
    return w

def local(gamma, p, modulus):
    squares = {b*b % modulus for b in range(modulus)}
    a_values = {759*A % modulus for A in squares}
    out = set()
    for u, v in product(range(modulus), repeat=2):
        if u%p == v%p == 0:
            continue
        re, im = mul(gamma, power((u, v), 4))
        for B in squares:
            a = (re+3090*B) % modulus
            if (im-20*B)%modulus == 0 and a in a_values and (a%p or B%p):
                out.add((a, B))
    return out

p3 = ((0, 1), (1, -1))
p5 = ((1, 1), (2, -1))
p23 = ((4, 1), (5, -1))
s = (-1, 2)
for f0, f1 in ((0, 0), (1, 1), (1, 3), (3, 1)):
    five = mul(power(p5[0], f0), power(p5[1], f1))
    rows = set()
    for a, b, i, j, k, e in product(p3, p23, (1, 3), (1, 3), (1, 2), (-1, 1)):
        re, im = mul(mul(five, s), mul(power(a, i), power(b, j)))
        rows.add((k*e*re, k*e*im))
    assert len(rows) == 64
    rows = {g for g in rows if local(g, 2, 32)}
    assert len(rows) == 4
    rows = {g for g in rows if local(g, 3, 3)}
    assert rows == ({(648, 530), (-54, 20)} if f0 == 0 else set())
    rows = {g for g in rows if local(g, 5, 5)}
    assert rows == ({(-54, 20)} if f0 == 0 else set())

A, B = -6160, 9487500
P, T = (F(3125), F(3125)), (F(0), F(0))

def add(Q, R):
    if Q is None:
        return R
    if R is None:
        return Q
    x, y = Q
    u, v = R
    if x == u and y == -v:
        return None
    slope = (v-y)/(u-x) if x != u else (3*x*x+2*A*x+B)/(2*y)
    w = slope*slope-A-x-u
    return w, slope*(x-w)-y

def vp(q, p):
    def v(n):
        assert n
        i = 0
        while n%p == 0:
            n //= p
            i += 1
        return i
    return v(q.numerator)-v(q.denominator)

def depth(Q, p):
    den = isqrt(Q[0].denominator)
    assert den*den == Q[0].denominator
    return vp(F(den), p)

def residue(q, p):
    return q.numerator * pow(q.denominator, -1, p) % p

U = add(P, T)
assert U == (3036, -3036)
gamma = (int(U[0])-3090, 20)
assert gamma == (-54, 20)
Q = None
actual = {}
for j in range(1, 26):
    Q = add(Q, P)
    if j in (7, 17, 23, 25):
        actual[j] = add(Q, T)

for p in (7, 19):
    assert pow(-11, (p-1)//2, p) == p-1
    assert sum((2*u*u+2*u-5)%p == 0 for u in range(p)) == 2
    rows = local(gamma, p, p)
    assert rows and all(B2 for _, B2 in rows)
    assert {a*pow(B2, -1, p)%p for a, B2 in rows} == {3036%p}

for j, ds in ((7, (1, 0)), (17, (0, 1)), (23, (1, 1)), (25, (0, 0))):
    Q = actual[j]
    x, y = Q
    D = x*x+A*x+B
    R, S = (x*x-B-89*y)/(D-x), 20*y/D
    c = -R*S/20
    r = (1+x/y)/(x-3036)
    assert r == x*(x-3125)/(y*(y-x))
    assert (-178-2*c+2*R, 40+2*S) == (
        4*r*(-44*(x-3080)+1100), 40*r*(x-3036)
    )
    for p, expected in zip((7, 19), ds):
        sign_y = 3036 if expected else -3036
        assert tuple(residue(q, p) for q in Q) == (3036%p, sign_y%p)
        assert depth(add(Q, P), p) == 0
        assert depth(add(Q, U), p) == expected
        assert vp(r, p) == -expected
    assert 3125%89 == 3036%89
    assert vp(r, 89) == (1 if j%4 == 1 else -1)
    assert vp(r, 89) == depth(add(Q, P), 89)-depth(add(Q, U), 89)

print("A+ twist masks and four oriented first-pole controls pass")
