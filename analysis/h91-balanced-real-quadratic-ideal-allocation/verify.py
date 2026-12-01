from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)
def mul(a,b,m=None):
    x,y=a; u,v=b
    p,q=x*u+250*y*v,x*v+y*u
    return (p,q) if m is None else (p%m,q%m)
def pell(k,m=None):
    base=BASE; r=(1,0)
    for b in reversed(bin(k)[2:]):
        if b=='1':
            r=mul(r,base,m)
        base=mul(base,base,m)
    return r
def W(z):
    return 100*z**4+36*z*z+5
def lin(k, a, l, b):
    return tuple(k*x + l*y for x, y in zip(a, b))

def conjugate(a):
    return a[0], -a[1]

def qm(a, b, d):
    x, y = a
    u, v = b
    return x*u+d*y*v, x*v+y*u

def norm(a, d):
    return qm(a, conjugate(a), d)[0]

def generator(n, r):
    f, g = (n, 0), (r, 1)
    while abs(norm(f, 11)//n) > 1:
        a = norm(f, 11)//n
        b = qm(f, conjugate(g), 11)[0]//n
        c = norm(g, 11)//n
        assert a*c-b*b == -11
        g = lin(1, g, round(Fraction(-b, a)), f)
        if abs(a) == 2:
            f = next(v for v in (lin(1, f, 1, g), lin(1, f, -1, g))
                     if norm(v, 11) == n)
        else:
            assert 0 < abs(norm(g, 11)//n) < abs(a)
            f, g = g, lin(-1, f, 0, g)
    assert norm(f, 11) == n and (f[0]-r*f[1]) % n == 0
    return f if f[0] > 0 else lin(-1, f, 0, g)

def balance(z, a):
    if a[1] % 2:
        a = qm(a, (10, 3), 11)
    C = 50*z*z+9
    assert (5*a[0]+C) % 22 == 0
    while a[0]**2 >= 100*W(z):
        a = qm(a, (199, 60 if a[1] < 0 else -60), 11)
    D, j = (5*a[0]+C)//22, 5*a[1]//2
    assert C < 11*D and D <= C//2
    assert D*(11*D-C)-j*j == 1
    return D, j

def gaussian_gcd(a, b):
    while b != (0, 0):
        d = norm(b, -1)
        q = tuple(round(Fraction(x, d)) for x in qm(a, conjugate(b), -1))
        a, b = b, lin(1, a, -1, qm(q, b, -1))
    return a

def coordinates(z, D, j):
    u = gaussian_gcd((D, 0), (j, 1))
    assert norm(u, -1) == D
    r = conjugate(u)
    w0 = qm(r, (j, 1), -1)
    assert all(x % D == 0 for x in w0)
    w = tuple(x//D for x in w0)
    v = lin(11, qm(r, r, -1), -1, qm(w, w, -1))
    assert all(x % 5 == 0 for x in v)
    pair = qm((2, 1), tuple(x//5 for x in v), -1)
    assert norm(pair, -1) == 5*W(z)
    return tuple(sorted(map(abs, pair)))

z = 22
p, q = 137, 19013
assert W(z) == 9*p*q
assert all(k % d for k in (p, q) for d in range(2, isqrt(k)+1))
roots = [[r for r in range(k) if r*r % k == 11] for k in (p, q)]
got = set()
for a, b in product(*roots):
    r = a+p*((b-a)*pow(p, -1, q) % q)
    g = generator(p*q, r)
    D, j = balance(z, (3*g[0], 3*g[1]))
    got.add((D, j, coordinates(z, D, j)))
assert got == {
    (2522, -2985, (6684, 8517)), (2522, 2985, (237, 10824)),
    (5777, -15075, (6771, 8448)), (5777, 15075, (348, 10821)),
}

for p, v in ((2,7), (3,3), (7,2), (23,2)):
    assert pell(E, p**v) == pell(S, p**v) == (1, 0)
    if p != 2:
        assert pow(5, (p-1)//2, p) == p-1
assert 2**6 * 3**3 * 7**2 * 23**2 == 44791488

p, t0, step = 1439, 1010400, 719*1439
assert pow(11, (p-1)//2, p) == p-1
assert pell(S*step, p**3) == (1, 826*p*p)
assert W(pell(E+205*S, p*p)[1]) % (p*p) == 276*p
# The step is identity plus p² times a fixed element, so W is affine
# in k modulo p³. Two evaluations determine the carry.
for k in (0, 1, 230):
    Z = pell(E+(t0+k*step)*S, p**3)[1]
    assert W(Z) % p**3 == ((757+516*k) % p)*p*p
assert (-757*pow(516, -1, p)) % p == 230
print("four allocations, uniform denominator, and frozen carry checked")