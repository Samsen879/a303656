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
assert pell(E, 11) == pell(S, 11) == (1, 0)

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

s = 2 * (2 * 199**2 - 1)
trace_values = (
    s-2, s+2, s+1, s, s*s+s-1, s-1, s**3+s*s-2*s-1,
    s*s-2, s**3-3*s+1, s*s-s-1,
)
factors = (
    [2]*6+[3]*2+[5]*2+[11], [2,2,199,199], [3,7,19,397],
    [2,79201], [5,379,419,31601], [23,71,97],
    [13,449,643,7561,140057], [2,31,404696671],
    [3,17,37,467,577,2647,2953], [18439,1360759],
)
periods = {}
for d, (value, fs) in enumerate(zip(trace_values, factors), 1):
    assert value == prod(fs) and all(map(prime, fs))
    for p in set(fs):
        if p % 8 != 1 or pow(11, (p-1)//2, p) != 1:
            continue
        a = next(a for a in range(p) if a*a % p == 11)
        u = pow(10+3*a, 4, p)
        assert pow(u, d, p) == 1
        assert all(pow(u, k, p) != 1 for k in range(1, d))
        v = start = pell(E, p)
        step = pell(S, p)
        period = 0
        while True:
            assert (50*v[1]**2+9) % p
            v = mul(v, step, p)
            period += 1
            if v == start:
                break
        periods[p] = period
assert periods == {79201:1, 31601:1, 97:7, 449:1, 7561:1,
                   140057:1, 577:17, 2953:1}

def gm(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u

def conj(a):
    return a[0], -a[1]

def lin(k, a, l, b):
    return tuple(k*x+l*y for x, y in zip(a, b))

def norm(a):
    return sum(x*x for x in a)

def gg(a, b):
    while b != (0, 0):
        d = norm(b)
        q = tuple((2*x+d)//(2*d) for x in gm(a, conj(b)))
        a, b = b, lin(1, a, -1, gm(q, b))
    return a

def div(a, b):
    d = norm(b)
    v = gm(a, conj(b))
    assert all(x % d == 0 for x in v)
    return tuple(x//d for x in v)

Z, D, H, j = 606, 2995457, 14588218, 6610475
C = 50*Z*Z+9
g = gcd(D, H)
A = (1, -j)
G = gg((g, 0), A)
B = div(A, gm(G, G))
delta = gg((D//g, 0), B)
zeta = div(B, delta)
assert norm(G) == g == 97
assert (norm(delta), norm(zeta)) == (D//g, H//g)
r, w = conj(gm(G, delta)), gm((0, 1), gm(G, zeta))
for overlap in (97, 1):
    d, h = norm(r), norm(w)
    dot, det = gm(conj(r), w)
    assert 11*d-h == C and det == 1 and d % 5 == 2 and dot % 5 == 0
    assert gcd(d, C) == overlap
    pi = div(lin(11, gm(r, r), -1, gm(w, w)), (5, 0))
    assert pi == (-2914375, -2234426) and norm(pi) == W(Z)
    xy = gm((2, 1), pi)
    assert xy == (-3594324, -7383227) and norm(xy) == 5*W(Z)
    r, w = lin(10, r, 3, w), lin(33, r, 10, w)

p = 1439
assert prime(p) and p % 4 == 3
assert W(pell(E+205*S, p*p)[1]) % (p*p) == 276*p
print("coprime control and frozen negative checked")