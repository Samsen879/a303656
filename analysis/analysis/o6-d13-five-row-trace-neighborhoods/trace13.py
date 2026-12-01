import sys
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from runpy import run_path

path,mode,p,q,radius = sys.argv[1:]
p,q,radius = map(int,(p,q,radius))
saved = sys.argv
sys.argv = saved[:1]
try:
    old = run_path(path)
finally:
    sys.argv = saved

A,F,E,R,e,L,H = (old[k] for k in ("A","F","E","R","e","L","H"))
P,Q = F[-2:]
phi = old["phi"]

def exact(a,b):
    n,r = divmod(a,b)
    assert not r
    return n

J1 = (3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,
      2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342)
J2 = (3,6,17,24,27,36,51,57,114,153,216,459,612,646,684,1224,
      2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,68,76,102,306,323,342)
J3 = (3,9,12,19,24,27,57,76,102,136,152,153,171,204,228,459,646,684,
      1224,2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,68,323)
records = (
 (3368738971,J1,(918,1026),4*19*19441*25480398173*647*806238245474547206594600647,
  "5c3477705d749bc1219795567a257f21212c0c968e6ccf345e3b42888d33c3b2",0),
 (3247669595,J2,(1026,),4*37*19441*956353*25480398173*30091*58207944947919348661687*647*184550026574684996930158826967425388484887691903651,
  "e55a02f47205a82afd027fa7a1209cc6665fb97fdfe526bdfc9d7d4578dbc993",0),
 (993846107,J3,(918,),4*37*956353*647,
  "477ff1dc7fdb8989868834b78a68fd6ca121be3ffc05b0050dd47bb309d1c316",1),
)
for tag,J,aur,dv,digest,placed73 in records:
    a = 8*exact(prod(phi(j) for j in J)*
                prod(gcd(phi(j),3**(j//6)+1+3**((j+6)//12)) for j in aur),dv)
    U,ok,bad = old["read"](a)
    assert (U%2**32,ok,bad)==(tag,F[:5],())
    assert a%3 and a%P and a%Q==0 and (a%73==0)==bool(placed73)
    assert gcd(a,phi(323))==phi(323)//647
    assert sha256(format(U,"x").encode()).hexdigest()==digest
    if tag==3368738971:
        a5=a
    print("five",tag,U%13**4)

if mode=="proof":
    raise SystemExit
if mode=="four":
    a0 = exact(13*old["b0"],2671208930023547)*14050887197395
    rows = (73,1181,29,53,P,Q)
    target = 0
else:
    a0 = a5
    target = int(mode)
    assert target in (P,Q)
    rows = F[:5]+(target,)
Uref,ok,bad = old["read"](a0)
if mode=="four":
    assert (Uref%2**32,ok,bad)==(1878567579,(73,1181,29,53),())
assert Uref%13**4==(1751 if mode=="four" else 19040)
b0 = exact(A,a0)
f=g=1
for prime,flag in ((P,p),(Q,q)):
    assert flag in (0,1)
    if a0%prime==0 and not flag:
        f *= prime
    if a0%prime and flag:
        g *= prime
aa,bb = exact(a0,f)*g,exact(b0,g)*f
pm = 13**5
mods = [32,pm]+[841 if j==29 else j for j in rows]

def tr(x,m):
    return (169*pow(aa*x,2,m)+pow(bb*pow(x,-1,m),2,m)+R)%m

r13 = f*pow(g,-1,pm)%pm
assert tr(r13,pm)==26*Uref%pm
sets = [[x for x in range(1,32,2) if tr(x,128)==26*27%128],[r13]]
for j in rows:
    index=F.index(j)+1
    assert all((pow(3,t,j)==1)==bool((i&index).bit_count()%2)
               for i,t in enumerate(E,1))
    ga,hb = 169*pow(aa,2,j)%j,pow(bb,2,j)
    ws=set()
    for sign in (-26,26):
        c=(R-sign)%j
        if ga:
            ws.update((z-c)*pow(2*ga,-1,j)%j
                      for z in old["roots"](c*c-4*ga*hb,j))
        elif c:
            ws.add(-hb*pow(c,-1,j)%j)
    xs=sorted({z for w in ws if w for z in old["roots"](w,j)})
    if j==29:
        stems=[[x+j*d for d in range(j) if
                old["row"](tr(x+j*d,j*j)*pow(26,-1,j*j)%(j*j),index,j)]
               for x in xs]
        assert all(len(s)==25 for s in stems)
        xs=[x for s in stems for x in s]
    sets.append(xs)

M = prod(mods)
parts = [[x*(M//m)*pow(M//m,-1,m)%M for x in ss] for ss,m in zip(sets,mods)]
S = 10**12
lo,hi = S*L//a0,-(-S*H//a0)
D = radius*isqrt(f*g*M*S//(hi-lo))
T = D//f
center = 2*f//g
ell,top = f*lo-S*g*center,f*hi-S*g*center
G,Jmod = S*g,S*g*M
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
