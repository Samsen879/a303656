from itertools import product
from math import gcd, isqrt

phases = (
    (64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040,
     183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440),
    (65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340,
     773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240),
)

def power(a, n, q):
    def mul(u, v):
        y, w = u
        x, z = v
        return (y*x+29*w*z)%q, (y*z+w*x)%q
    b = (1, 0)
    while n:
        if n & 1:
            b = mul(b, a)
        a = mul(a, a)
        n //= 2
    return b

def pell(n, q):
    return power((9801, 1820), n, q)

def t(w):
    return 40500*w**4 + 1620*w*w

def prime(p):
    return p > 1 and all(p%d for d in range(2, isqrt(p)+1))

def gn(a):
    return a[0]**2+a[1]**2

def gm(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u

def gc(a):
    return a[0], -a[1]

def gd(a, b):
    x, y = gm(a, gc(b))
    n = gn(b)
    assert x % n == y % n == 0
    return x//n, y//n

def gg(a, b):
    while b != (0, 0):
        n = gn(b)
        x, y = gm(a, gc(b))
        x, y = gm(b, ((2*x+n)//(2*n), (2*y+n)//(2*n)))
        a, b = b, (a[0]-x, a[1]-y)
    return a

def normalize(a, d):
    g = gcd(*a, d)
    a, d = (a[0]//g, a[1]//g), d//g
    g = gg(a, (d, 0))
    assert gn(g) == d
    return gd(a, gm(g, g))

def D(w, k):
    return 1800*k*w*w-k*k+36*k-64

def extract(w, k, v):
    assert k > 0 and v*v == D(w, k)
    u = k
    gamma = (1, 0)
    while u % 2 == 0:
        gamma = gm(gamma, (1, 1))
        u //= 2
    r = (v*pow(8, -1, u))%u if u > 1 else 0
    assert (r*r+1)%u == 0
    gamma = gm(gamma, gg((u, 0), (r, 1)))
    assert gn(gamma) == k
    f = normalize(gm(gamma, (k-8, v)), 2*k)
    g = normalize(gm(gamma, (-k-8, v)), 2*k)
    product_fg = gm(f, g)
    divisor = next(d for d in ((2, 1), (2, -1))
                   if all(c % 5 == 0 for c in gm(product_fg, gc(d))))
    out = gd(product_fg, divisor)
    assert gn(f) == 450*w*w+5 and gn(g) == 450*w*w+13
    assert gn(out) == t(w)+13
    return out

w = 1820
f, g = (32878, 20239), (17678, 34323)
assert gn(f) == 450*w*w+5 and gn(g) == 450*w*w+13
delta = (f[0]-g[0], f[1]-g[1])
k, v = gn(delta), 2*gm(f, gc(delta))[1]
assert k == 429399056
out = extract(w, k, v)
assert t(w)+13 == 251872962**2+617191837**2
assert t(w)+36 == 430672944**2+508808970**2
print("literal m=1, off the protected phases:", k, v, out)

def reps(a, b):
    return {gm(gm((a[0], i*a[1]), (b[0], j*b[1])), z)
            for i,j in product((-1,1), repeat=2)
            for z in ((1,0),(0,1),(-1,0),(0,-1))}

for p, z in ((5,(2,1)), (13,(3,2)), (298116001,(17199,1520)),
             (114660001,(9360,5201))):
    assert prime(p) and p%4 == 1 and gn(z) == p
F = reps((2,1), (17199,1520))
G = reps((3,2), (9360,5201))
ks = {gn((a-c,b-d)) for (a,b),(c,d) in product(F,G)}
assert (len(F),len(G),len(ks)) == (16,16,32)
for (r,m), ps, expected in zip(
        phases, ((11,19,23), (11,19,23,29,31,37)),
        ([32,21,11,0], [32,21,11,5,2,1,0])):
    left, counts = set(ks), [len(ks)]
    for p in ps:
        assert pell(m,p) == (1,0)
        w = pell(r,p)[1]
        sq = {x*x%p for x in range(p)}
        left = {k for k in left if D(w,k)%p in sq}
        counts.append(len(left))
    assert counts == expected
    assert pell(m,4259**2) == (1,0)
    assert (2*t(pell(r,4259**2)[1])+73)%4259**2 == 4259*4017
    print("seed covers on the protected phase:", counts)

panel = ((3,0),(7,0),(7,2),(11,0),(11,3),(19,0),(23,0),(23,3),
         (23,7),(23,8),(43,1),(43,14),(67,10),(67,20),(67,22),
         (103,25),(107,11))
bad = set()
for p,s in panel:
    assert prime(p) and p%4 == 3 and p != 29
    q = p*p
    d = pow(1-29*s*s,-1,q)
    a = ((1+29*s*s)*d%q, 2*s*d%q)
    h = p-(1 if pow(29,(p-1)//2,p) == 1 else -1)
    two = h & -h
    assert all(r%two == m%two == 0 for r,m in phases)
    assert power(a,p*(h//two),q) == (1,0)
    for e in range(45):
        val = (t(a[1])+e)%q
        if val and val%p == 0:
            bad.add(e)
    if (p,s) == (7,2):
        assert (t(a[1])+13)%q == 7
    if (p,s) == (103,25):
        assert (t(a[1])+4)%q == 67*103
assert sorted(set(range(45))-bad) == [0,5,9,16,17,18,26,29]
print("all fixed uniform curve covers, surviving offsets:", sorted(set(range(45))-bad))

forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
rows = (
 ((2,73,4259),(2,-19,19),(1,34,1907),(1,36,23),(2,53,227),
  (2,9,587),(1,37,107),(2,85,59),(2,89,383),(2,-31,31),
  (2,29,163),(2,37,719),(2,41,431),(2,45,2467),(1,41,103),
  (2,-23,283),(2,61,331),(2,5,1123),(2,65,223),(1,40,439),
  (2,1,179),(2,13,1523),(1,32,347),(2,25,1019),(2,81,1447),
  (2,49,23),(2,17,1399)),
 ((2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
  (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
  (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
  (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
  (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
  (2,65,223),(2,81,2459),(1,41,419)),
)
def vp(n, p):
    a = 0
    while n%p == 0:
        a += 1
        n //= p
    return a

assert len(forms) == 47 and 9801**2-29*1820**2 == 1
for (r,m), table in zip(phases, rows):
    assert all(pell(r,p*p) == pell(m,p*p) == (1,0) for p in (7,11))
    for c,e,p in table:
        assert (c,e) in forms and prime(p) and p%4 == 3
        assert pell(m,p*p) == (1,0)
        res = (c*t(pell(r,p*p)[1])+e)%(p*p)
        assert res and res%p == 0
    for c,e in forms-{(c,e) for c,e,_ in table}:
        a = vp(e,2)
        assert (a <= 4 and e//2**a%4 == 3) or any(vp(e,p) in (1,3) for p in (3,7,11))
print("47 exclusions on each phase, exact e=73 retained")

def screen(a,b,classes,m):
    sq = {x*x%m for x in range(m)}
    return [d for d in classes if any(
        (d*u**4+a*u*u*v*v+(b//d)*v**4)%m in sq
        for u in range(m) for v in range(m) if gcd(u,v,m)==1)]

assert screen(-7,1,(-1,1),16) == [1]
assert screen(14,45,(-15,-5,-3,-1,1,3,5,15),9) == [-5,-1,1,5]
assert [1+sum((y*y-x*(x*x-7*x+1))%p==0 for x in range(p) for y in range(p))
        for p in (7,11)] == [8,8]
print("replacement-conic descent: rank 0 and torsion order 2")
