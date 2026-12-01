import sys
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from runpy import run_path

path,target,dy,g,radius = sys.argv[1:]
target,dy,g,radius = map(int,(target,dy,g,radius))
assert target in (0,1181,5301533) and dy in (1,3) and g in (1,73)
saved = sys.argv
sys.argv = saved[:1]
try:
    old = run_path(path)
finally:
    sys.argv = saved

A,F,E,e,R,L,H = (old[k] for k in ("A","F","E","e","R","L","H"))
P,Q = F[-2:]
a0 = 13*old["b0"]//2**(3-dy)
b0,rem = divmod(A,a0)
assert not rem and a0%3 and a0%(2**(dy+1))==2**dy
assert a0%P==0 and a0%Q and a0%73
assert b0%P and b0%Q==b0%73==0
f = 1
aa,bb = a0*g,b0//g
assert aa*bb==A
rows = (73,29,5501,53,P,target) if target else (73,1181,29,53,P,Q)
mods = [32,13]+[841 if p==29 else p for p in rows]

def trace(x,m):
    return (169*pow(aa*x,2,m)+pow(bb*pow(x,-1,m),2,m)+R)%m

sets = [[x for x in range(1,32,2) if trace(x,128)==26*27%128],
        [bb*pow(8*e,-1,13)%13]]
for p in rows:
    j = F.index(p)+1
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    ga,hb = 169*pow(aa,2,p)%p,pow(bb,2,p)
    ws = set()
    for sig in (-26,26):
        w = (R-sig)%p
        if ga:
            ws.update((z-w)*pow(2*ga,-1,p)%p
                      for z in old["roots"](w*w-4*ga*hb,p))
        elif w:
            ws.add(-hb*pow(w,-1,p)%p)
    xs = sorted({x for w in ws if w for x in old["roots"](w,p)})
    if p==29:
        stems = [[x+p*k for k in range(p)
                  if old["row"](trace(x+p*k,p*p)*pow(26,-1,p*p)%(p*p),j,p)]
                 for x in xs]
        assert all(len(stem)==25 for stem in stems)
        xs = [z for stem in stems for z in stem]
    sets.append(xs)
print("panel",target,dy,g,sets[:2])

M = prod(mods)
parts = [[x*(M//m)*pow(M//m,-1,m)%M for x in ss]
         for ss,m in zip(sets,mods)]
S = 10**12
lo,hi = S*L//a0,-(-S*H//a0)
D = radius*isqrt(g*M*S//(hi-lo))
T = D
center = 0
ell,top = lo,hi
G,Jmod = S*g,S*g*M

if dy==3:
    fixtures = {
        73: (2900171,35386208603,1673559387,(73,29,53),
             "aa83c74f05a25ef55e63934e1f442d63982af4d8640df79e3da7be7f2150a20c"),
        1: (14050887197395,2671208930023547,1878567579,(73,1181,29,53),
            "a0c80edc374fba92c890d8d9061c8c426614ff528a6cf18549afbd2063105734"),
    }
    x,t,tag,profile,digest = fixtures[g]
    a,rem = divmod(aa*x,t)
    assert not rem and a%3 and (a&-a)==8
    assert (a%73==0)==(g==73) and a%P==0 and a%Q
    U,ok,bad = old["read"](a)
    assert L<=a<=H and ok==profile and not bad and U%2**32==tag
    assert gcd(a,old["phi"](323))==old["phi"](323)//647
    assert sha256(format(U,"x").encode()).hexdigest()==digest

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
