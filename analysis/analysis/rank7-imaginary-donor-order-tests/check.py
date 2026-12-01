from math import gcd, isqrt, lcm

class Factor(Exception):
    pass

def scalar(n, k, point):
    def add(p, q):
        if p is None:
            return q
        if q is None:
            return p
        x, y = p
        z, w = q
        if x == z and (y+w) % n == 0:
            return None
        d, a = (2*y, 3*x*x) if p == q else (z-x, w-y)
        g = gcd(d, n)
        if g != 1:
            if g == n:
                raise ArithmeticError("full nonunit")
            raise Factor(g)
        slope = a * pow(d, -1, n) % n
        h = (slope*slope - x-z) % n
        return h, (slope*(x-h)-y) % n

    r = None
    point = tuple(a % n for a in point)
    for bit in bin(k)[2:]:
        r = add(r, r)
        if bit == "1":
            r = add(r, point)
    return r

def torus(n, k, g):
    def product(u, v):
        a, b = u
        c, d = v
        return (a*c-3*b*d) % n, (a*d+b*c) % n
    r = (1, 0)
    for bit in bin(k)[2:]:
        r = product(r, r)
        if bit == "1":
            r = product(r, g)
    return r

def cm_lcm(p, t, v):
    assert t*t + 3*v*v == 4*p and (t+v) % 2 == 0
    h = (t, (t+3*v)//2, (t-3*v)//2)
    return lcm(*(p+1+e for a in h for e in (a, -a)))

def torus_probe(n, s, t, v, L):
    inv = pow(2*s, -1, n)
    a, b = t*inv % n, v*inv % n
    assert (a*a + 3*b*b) % n == 1
    return gcd(n, torus(n, L, (a, b))[1])

def split(n, L, x, y):
    assert gcd(n, 6*(y*y-x**3)) == 1
    try:
        scalar(n, L, (x, y))
    except Factor as e:
        return e.args[0]
    return 1

z = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, r = divmod(z, 441*39929)
assert r == 0 and C.bit_length() == 832
s = isqrt(C) + 452
P = s*s - C
t = -18369324951599665126107783674098631081826390117883956000207315011
v = 8846441649059683625486100258933045617759570800080625900329036073
x = 59437800130008902627085054927101077009281183138684271221493997527074180956917607823660637731968689695410387813922184814882056508
y = 68623829320677658396137844536606865580135801623970152566233865995583212272142410962371045551617148762883364939867968607573665369
B = (y*y-x**3) % P
K = x**3+B
assert scalar(P, 175309897, (x, y)) is not None
assert scalar(P, P+1-t, (x, y)) is None
L = cm_lcm(P, t, v)
assert L.bit_length() == 2547
for b, point in ((y*y-x**3, (x, y)), (B*K**3, (K*x, K*K))):
    assert (point[1]**2-point[0]**3-b) % C == 0
    assert gcd(C, 6*b) == 1
    assert scalar(C, L, point) is not None
assert torus_probe(C, s, t, v, L) == 1

L0 = cm_lcm(31, 4, 6)
assert L0 == 3521700
assert 24**2-31 == 545 == 23**2+4**2
assert split(545, L0, 1, 2) == 5
assert 30**2-31 == 869 == 11*79 and 869 % 121 != 0
assert split(869, L0, 1, 2) == 11
assert 54**2-31 == 2885 and torus_probe(2885, 54, 4, 6, L0) == 5
print("832-bit C: both elliptic outputs affine; torus gcd 1")
print("Controls: 545 -> 5, 869 -> 11, 2885 -> 5 (torus)")
