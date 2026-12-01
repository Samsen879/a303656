import runpy
from pathlib import Path
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("verify_fixed.py"))).items() if not k.startswith("__")})
a0=a6
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json

def div(n,d):
    q,r = divmod(n,d)
    assert r == 0
    return q

def sha(n):
    return sha256(format(n,"x").encode()).hexdigest()

assert sha(a0) == "b39521a605fbc7b9dc221a01c1e364462bdaa985a10b02f74a3cdc9f18c247d5"
b0 = div(A,a0)
stock = runpy.run_path(str(Path(__file__).with_name("inventory.py")))["atoms"]

splits = {
    "f9fee1c4e1e31ae6969ff9cd84c13c47f97be4c4db589226cd11bed94950bf28": 16437736153,
    "451b88811e05e78bf7c181f3a49e199cc1a2685ad40fd0a785a9ca8f1dc646f0": 42145615009,
}
held_hash = "535a52f4c99a0a580d5e9d433d9b01fb8ba86cdb481fdf2d4eb53b9937ecb6dc"
items, parents = [], []
forced = [(19,1)]
for z,cap in stock:
    if z == 19:
        assert cap==2 and a0%19==b0%19==0 and a0%361 and b0%361
        continue
    assert cap==1 and (a0%z==0)!=(b0%z==0)
    side = 1 if b0%z==0 else -1
    if sha(z) in splits:
        f = splits[sha(z)]
        g = div(z,f)
        assert 1<f<z and gcd(f,g)==1
        assert all(f%k for k in range(2,isqrt(f)+1))
        forced.append((f,side))
        parents.append((f,g,side,z))
    else:
        items.append((z,side))

items.sort()
held = next(z for z,s in items if sha(z)==held_hash and s==-1)
assert held.bit_length()==2739 and all(z!=held for z,_ in items[:152])
forced.append((held,-1))
items = items[:152]
assert len(items)==152 and len(parents)==2
assert sha(prod(z for z,_ in items)) == (
    "94483ad0873d821bbc663e4a0c5bd17859d9cce1cfe87db7eff62be12677da93")

groups = [[] for _ in range(8)]
for j in range(19):
    for i,z in enumerate(items[-8*(j+1):len(items)-8*j]):
        groups[i if j%2==0 else 7-i].append(z)
codes = (164981,170134,409449,115416,277145,340795,443777,343652)
assert all(k>>19==0 for k in codes)
moves = forced+[(z,s) for bank,k in zip(groups,codes)
                for i,(z,s) in enumerate(bank) if k>>i&1]
u = prod(z for z,s in moves if s==1)
v = prod(z for z,s in moves if s==-1)
assert gcd(u,v)==1 and b0%u==a0%v==0
a = div(a0*u,v)
b = div(A,a)
for f,g,side,z in parents:
    dst,src_axis = (a,b) if side==1 else (b,a)
    assert dst%f==src_axis%g==0 and dst%g and src_axis%f and a%z and b%z
assert a%361==0 and a%19**3
assert (sha(a),sha(b)) == (
    "97361a440781b0191895936437e7d79e2204da0eecbdccdb87d098ded35d24d2",
    "1ac784cd317cfc9c0ac30374ff796485685752ac1bef95471dbf6fb5f6c4bbaf")

# Anchor of the 59-word plus family, followed by mask 15.
tmp = div(e,prod(gcd(e,phi(j)) for j in (2736,139536)))
tmp *= prod(gcd(d,phi(j)) for j in (16,48,5168))
core = 244739633*div(tmp,gcd(tmp,17*193*97*577*769)*3**22597)
D = core*3**22603
d15 = div(D*phi(304)*phi(2736),3**576*phi(432)*phi(912))
e15 = div(S,d15)
assert d15%3**22027==0 and d15%3**22028
assert sha(d15)=="373650816c0029a0151ec53ca09d9c2b40484218a0f478fc30be370495af1093"
assert a%13==0 and a//13%13==3 and d15%13==5*(a//13)%13==2

R = 169*d15*d15+e15*e15
W = 26*V-R
delta = isqrt(W*W-676*A*A)
L,H = isqrt((W-delta-1)//338)+1,isqrt((W+delta)//338)
assert L*v<=a0*u<=H*v and v*pow(u,-1,13)%13==12

x = div(3*b+2*e15-13*(3*a+2*d15),26)
y = div(-2*b+3*e15-13*(-2*a+3*d15),26)
U = B+2*(x*x+y*y)
Z = ((x,y),(x+3*a,y-2*a),(x+2*d15,y+3*d15),
     (x+3*a+2*d15,y-2*a+3*d15))
assert [2*(r*r+s*s) for r,s in Z]==[U-B,U-C,U+C,U+B]

def gaussian(i,j):
    r,s = Z[i]
    p,q = Z[j]
    return 2*(r*p-s*q),2*(r*q+s*p)

mn,pl = gaussian(0,3),gaussian(1,2)
assert [r*r+s*s for r,s in (mn,pl)]==[U*U-B*B,U*U-C*C]
assert tuple(s-r for r,s in zip(mn,pl))==(24*a*d15,10*a*d15)
assert 26*U==169*a*a+b*b+R and (U%64,U%3)==(27,2)
n0,n = 25+B*B,25+U*U
assert n0<n<=2*n0 and 10**18*n//n0==1807304190649778139

def vp(w,p):
    assert w>0
    k=0
    while w%p==0:
        w//=p
        k+=1
    return k

vals = [tuple(vp(U*U-3**t,p) for t in E) for p in F]
assert vals[0]==(0,)*7
rows = tuple(p for j,(p,vs) in enumerate(zip(F,vals),1)
             if vs==tuple((i&j).bit_count()%2 for i in range(1,8)))
assert rows==F[1:]
assert all((U*U-pow(3,t,p))%p for t in E for p in I)
assert (U%2**32,sha(U))==(
    649240347,"e683b6c5ba42e0913b469b650edfaf86f8a27ca2ac4a9530b47dca59048acc29")
print(U%2**32, rows, [U%(p*p) for p in F])
