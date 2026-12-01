from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from runpy import run_path
import sys

path, target, g, f, radius = sys.argv[1:]
target, g, f, radius = map(int, (target, g, f, radius))
saved = sys.argv
sys.argv = saved[:1]
try:
    old = run_path(path)
finally:
    sys.argv = saved

F, a0, b0, R, L, H = (old[k] for k in ("F", "a0", "b0", "R", "L", "H"))
P, Q = F[-2:]
assert target in (1181, Q) and g in (1, P) and f in (1, Q)
assert a0 % f == b0 % g == 0 and gcd(f, g) == 1
aa, bb = a0 // f * g, b0 // g * f
rows = (73, 29, 5501, 53, P, target)
mods = [32, 13] + [841 if p == 29 else p for p in rows]

def switched(p):
    a, b = 169 * pow(aa, 2, p) % p, pow(bb, 2, p)
    roots = old["roots"]
    ws = set()
    for sig in (-26, 26):
        c = (R - sig) % p
        if a:
            ws.update((z-c)*pow(2*a, -1, p) % p
                      for z in roots(c*c-4*a*b, p))
        elif c:
            ws.add(-b*pow(c, -1, p) % p)
    return sorted({x for w in ws if w for x in roots(w, p)})

def scale_set(xs, m):
    return [f*pow(g, -1, m)*x % m for x in xs]

sets = [scale_set((1, 15, 17, 31), 32), scale_set((1,), 13)]
for p, m in zip(rows, mods[2:]):
    if p in (f, g):
        sets.append(switched(p))
    else:
        xs = old["lift29"]() if p == 29 else old["menu"](p)
        sets.append(scale_set(xs, m))

M = prod(mods)
parts = [[x*(M//m)*pow(M//m, -1, m) % M for x in ss]
         for ss, m in zip(sets, mods)]
D = radius*isqrt(f*g*M-1)
T = D//f
S = 10**12
lo, hi = S*L//a0, -(-S*H//a0)
center = 2*f//g
ell, top = f*lo-S*g*center, f*hi-S*g*center
G, Jmod = S*g, S*g*M

def points(c):
    z = (c-center) % M
    r0, r1 = M, z
    q0, q1, e0, e1 = 0, 1, -M, z
    while r1:
        h, r = divmod(r0, r1)
        q = q0+h*q1
        if q > T:
            break
        q0, q1, e0, e1 = q1, q, e1, e0+h*e1
        r0, r1 = r1, r
    det = q1*e0-q0*e1
    assert abs(det) == M
    if det < 0:
        q0, e0 = -q0, -e0
    A1, B1 = G*e1-ell*q1, top*q1-G*e1
    A0, B0 = G*e0-ell*q0, top*q0-G*e0
    for j in range(-(max(0,T*A1)//Jmod), max(0,T*B1)//Jmod+1):
        i0, i1 = -((j*q0-1)//q1), (T-j*q0)//q1
        if j == 0:
            i0, i1 = max(i0,1), min(i1,1)
        for coefficient, constant in ((A1,j*A0), (B1,j*B0)):
            if coefficient > 0:
                i0 = max(i0, -(constant//coefficient))
            elif coefficient < 0:
                i1 = min(i1, constant//(-coefficient))
            elif constant < 0:
                i1 = i0-1
                break
        for i in range(i0, i1+1):
            if gcd(i,j) != 1:
                continue
            t = i*q1+j*q0
            if gcd(t,M) != 1:
                continue
            x = center*t+i*e1+j*e0
            u,v = g*x,f*t
            if gcd(u,f) != 1:
                continue
            assert (x-c*t)%M == 0 and 1 <= v <= D
            yield u,v

join, receipt = sha256(), sha256()
njoin, nden, nboth = 0, 0, 0
cb, db = (M.bit_length()+7)//8, ((3*D).bit_length()+7)//8
batch = []

def flush():
    global nden, nboth
    layer = [v for _,_,v in batch]
    if not layer:
        return
    while len(layer) > 1:
        layer = [layer[i]*layer[i+1] if i+1<len(layer) else layer[i]
                 for i in range(0,len(layer),2)]
    common = gcd(a0,layer[0])
    for c,u,v in batch:
        if common%v:
            continue
        nden += 1
        receipt.update(f"{c},{u},{v}\n".encode())
        if b0%u:
            continue
        nboth += 1
        a = a0//v*u
        if L<=a<=H and u%3 and v%3:
            U,ok,bad = old["read"](a)
            print("literal",U%2**32,ok,bad)
    batch.clear()

for vals in product(*parts):
    c = sum(vals)%M
    cc = c.to_bytes(cb,"little")
    for u,v in points(c):
        njoin += 1
        join.update(cc+u.to_bytes(db,"little")+v.to_bytes(db,"little"))
        batch.append((c,u,v))
        if len(batch)==4096:
            flush()
flush()
print(target,g,f,D,prod(map(len,sets)),njoin,nden,nboth)
print(join.hexdigest(),receipt.hexdigest())
assert nboth==0
