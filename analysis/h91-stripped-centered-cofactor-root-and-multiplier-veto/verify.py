from fractions import Fraction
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
def residue(t, m):
    return W(pell(E+t*S, m)[1]) % m

p, M = 1439, 2017
assert all(q % d for q in (p, M) for d in range(2, isqrt(q)+1))
assert p % 4 == 3 and M == 44**2+9**2
t = 1010400 + 924*719*p
period = 719*p*p*1009*M
assert (t, period) == (957018684, 3030034285770047)
assert pell(S*period, p**3) == pell(S*period, M*M) == (1, 0)
assert residue(t, p**3) == 1232*p*p
assert residue(t, M*M) == 1186*M
assert residue(205, p*p) == 276*p

D = p*p*M
u = 1186*pow(p*p, -1, M) % M
assert u == 1272
nodes = sorted(a*pow(u, -1, M) % M for a in range(M) if a*a % M == 11)
assert nodes == [851, 1166]
G = max(nodes[1]-nodes[0], M+nodes[0]-nodes[1])
assert G == 1702 and (G-1)**2 > 1400*M+20
assert E>=2
assert 50*pell(2)[1]**2+9 > 275*D*D
assert 44**2*((275*D*D)**2+44) < 50**2*(275*D*D)**2  # retains centering margin

for q in (2**7, 3**3, 7**2, 23**2):
    assert pell(E, q) == pell(S, q) == (1, 0)
mods = (2**16, 3**6, 7**4, 23**4)
squares = [{x*x % q for x in range(q)} for q in mods]
assert [len(a) for a in squares] == [10924, 274, 1051, 134091]
assert [
    h for h in range(1, 300)
    if all((11+5*pow(D, -1, q)*h) % q in a for q, a in zip(mods, squares))
] == [37, 133, 142, 262, 289]

def first(n, cap):
    for h in range(1, cap+1):
        x = isqrt(11+h*n)
        if 2*x < n and x*x == 11+h*n:
            return h, x

def gm(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u

def gg(a, b):
    while b != (0, 0):
        x, y = b
        d = x*x+y*y
        q = tuple(round(Fraction(v, d)) for v in gm(a, (x, -y)))
        a, b = b, tuple(x-y for x, y in zip(a, gm(q, b)))
    return a

z, M, U = 22, 137, 19013
assert W(z) == 9*M*U and M == 11**2+4**2
assert first(U, 2390) == (2390, 6741)
assert first(M*U, 240694) == (240694, 791805)
i = (50*z*z+9)*6741*pow(22, -1, U) % U
assert i == 195 and (i*i+1) % U == 0
pair = gm(gm((2, 1), (33, 12)), gg((U, 0), (i, 1)))
assert pair == (348, -10821)
assert sum(x*x for x in pair) == 5*W(z)