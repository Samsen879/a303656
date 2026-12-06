from pathlib import Path
from hashlib import sha256
import sys
from ast import literal_eval
motion_text=sys.stdin.read()
d=Path(__file__).resolve().parent/"frozen"
a=d/"771/rankzero_sixth.py"
b=d/"raw_k51.py"
sys.argv=[str(a),str(a.parent/"base205")]
sys.dont_write_bytecode=True
src=a.read_text()
assert sha256(a.read_bytes()).hexdigest()=="ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5"
assert sha256(b.read_bytes()).hexdigest()=="16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05"
N={}
exec(compile(src.split("    C = {}",1)[0]+"    return F,raw\n",str(a),"exec"),N)
V={}
exec(compile(b.read_text().split("from hashlib import sha256")[0],str(b),"exec"),V)
F,raw=N["build"](14)
original=V["original"]
p=11;m=p**17
alpha=(1,47,9,0)
A=(
(1298904049164, 389286931, 72695256, 14234982, 11083231),
(1908469693082, 230683475, 43077910, 8435562, 207540767),
(2665348428244, 347824862, 64952598, 12716531, 26981905),
(224141161339, 97419795, 18172491, 3540727, 39103927),
(566881034881, 283631249, 52966470, 10365358, 90686106),
(1143754717420, 170440787, 31826021, 6235496, 118891932),
(2627775407748, 275163581, 51384648, 10057512, 16268444),
(2229511743631, 316840898, 59169249, 11575567, 53525070),
(1760786503439, 241189234, 45040266, 8814457, 71148115),
(2196984699048, 349958268, 65350908, 12792200, 60645799),
(1293058481524, 93545672, 17467160, 3422554, 168405495),
)
def val(x):
    if x%m==0:return 17
    z=0
    while x%p==0:
        x//=p
        z+=1
    return z
def out(v,ambient=False):
    f,x=raw(alpha,v,17)
    if ambient:
        ff=original(x,m)
        assert tuple(ff)==F(x,m)
        assert tuple(ff[j] for j in (14,15,28,29,30,31))==f
        return f,x,ff
    return f

from itertools import product
from math import comb,prod,factorial
from collections import defaultdict
X=(194,110,18,3,5)
I=sorted((e for e in product(range(6),repeat=5) if sum(e)<=5),key=lambda e:(sum(e),e))
B={}
C=defaultdict(lambda: [0]*6)
def falling(k):
    a=[1]
    for j in range(k):
        a=[v-j*u for v,u in zip([0]+a,a+[0])]
    return [x*pow(factorial(k),-1,m)%m for x in a]
J=[falling(k) for k in range(6)]
for e in I:
    v=tuple(s+p*t for s,t in zip(X,e))
    f=list(out(v))
    for h in product(*(range(t+1) for t in e)):
        if h==e:continue
        f=[x-y*prod(comb(t,u) for t,u in zip(e,h)) for x,y in zip(f,B[h])]
    B[e]=tuple(x%m for x in f)
    for h in product(*(range(t+1) for t in e)):
        k=prod(J[t][j] for t,j in zip(e,h))
        C[h]=[(x+k*y)%m for x,y in zip(C[h],B[e])]
assert len(C)==252
source_hash=sha256(repr(sorted(C.items())).encode()).hexdigest()
assert source_hash=="fb24e986d3cccf9cd18d4fc423d73a608c7a97fc3aa7502abb5037ba4253c716"
print("SOURCE17",source_hash,flush=True)

def polyadd(*terms,mod=p*p):
    f=defaultdict(int)
    for scale,g in terms:
        for e,v in g.items():f[e]=(f[e]+scale*v)%mod
    return {e:v for e,v in f.items() if v}
def polymul(f,g,mod=p*p):
    h=defaultdict(int)
    for e,v in f.items():
        for a,c in g.items():
            k=tuple(x+y for x,y in zip(e,a));h[k]=(h[k]+v*c)%mod
    return {e:v for e,v in h.items() if v}
def comp(f,z,mod=p*p):
    h=defaultdict(int)
    for e,v in f.items():
        r={(0,)*len(next(k for g in z for k in g)):v}
        for g,k in zip(z,e):
            for j in range(k): r=polymul(r,g,mod)
        for k,c in r.items():h[k]=(h[k]+c)%mod
    return {e:v for e,v in h.items() if v}
entries=[literal_eval(s[5:]) for s in motion_text.splitlines()
         if s.startswith("PACK ")]
assert len(entries)==len({q for q,ab,v,h in entries})==21
assert sum(s.startswith("SHEET ") for s in motion_text.splitlines())==20
data=[]
corner=None
for q,ab,v,h in entries:
    i,j,l=q
    assert ab==((8*i+7*j+6*l)%p,(5*j+l)%p)
    _,coords=raw(alpha,v,16)
    assert not any(original(coords,p**16)) and not any(F(coords,p**16))
    assert N["r"].digest(coords)==h
    if ab==(5,7):
        corner=v
    else:
        data.append((q,v))
assert len(data)==20 and corner is not None
d0=(64,2,74,6,33);d1=(7,0,4,9,0)
def units(n):
    return [tuple(int(i==j) for i in range(n)) for j in range(n)]
def div(f,k):
    assert all(c%p**k==0 for c in f.values())
    return {e:c//p**k for e,c in f.items()}
E=units(7);O=(0,)*7
E5=units(5);Z=(0,)*5
ii,jj,a,b,c=[{e:1} for e in E5]
z4=polyadd((6,ii),(10,jj),mod=p)
z0=polyadd((-1,a),(6,b),(3,c),(-2,z4),mod=p)
normal=[ii,jj,z0,a,b,c,z4]
g=polyadd((7,ii),(5,jj),(1,a),(1,b),(2,c),mod=p)
gg=polymul(g,g,p)
H=[{u:n%p for u,n in zip(E,(0,0,5,5,3,7,10)) if n},
   {u:n%p for u,n in zip(E,(2,7,6,6,8,4,8)) if n}]
led=[]
for q,v in data:
    i,j,l=q
    al,be=(8*i+7*j+6*l)%p,(5*j+l)%p
    x,y=(al-5)%p,(5*(al-5)+3*(be-7))%p
    subs=[{O:(t-w)//p,E[0]:p*u,E[1]:p*p*r,E[j+2]:p**3}
          for j,(t,w,u,r) in enumerate(zip(v,X,d0,d1))]
    Q=[comp({e:c[j] for e,c in C.items() if c[j]},subs,m) for j in range(4)]
    rows=[Q[0],polyadd((1,Q[1]),(-6*p,Q[0]),mod=m),
          Q[2],polyadd((1,Q[3]),(-7*p,Q[2]),mod=m)]
    R=[{e:c%p for e,c in div(f,w).items() if c%p}
        for f,w in zip(rows,(9,11,14,16))]
    assert R[:2]==H,(q,R[:2])
    got=[comp(f,normal,p) for f in R[2:]]
    expect=[polyadd((4,gg),(8*x+6*y,g),mod=p),
            polyadd((6,gg),(9*x+3*y,g),(2*x*x+10*y*y,{Z:1}),mod=p)]
    assert got==expect,(q,got)
    led.append((q,tuple(tuple(sorted(f.items())) for f in R)))
    assert x*y==0 and (x or y)
    print("PARAMETER_COEFFICIENTS",q,x,y,flush=True)
coeff_hash=sha256(repr(led).encode()).hexdigest()
assert coeff_hash=="70e3b62fbe9e3976ee181e504f6de19c6c84d89204b875466e1b80196205d3ea"
print("PARAMETER_SHA",coeff_hash,flush=True)

def key(v):
    return tuple(z%p**4 for z in v)
ij={((a+7*b+5*c+111*d)%p**2,(b+7*c+9*d)%p)
    for a,b,c,d in product(range(2*p-1),range(p),range(p),range(p))}
assert len(ij)==p**3
M={key(p*p*a*i+p**3*b*j for a,b in zip(d0,d1)) for i,j in ij}
assert len(M)==p**3
def coset(v):
    return {key(a+b for a,b in zip(v,w)) for w in M}
groups={}
cover=set()
for q,v in data:
    i,j,l=q
    a,b=(8*i+7*j+6*l)%p,(5*j+l)%p
    x,y=(a-5)%p,(5*(a-5)+3*(b-7))%p
    T=coset(v)
    groups.setdefault(min(T),[]).append((x,y))
    cover.update(T)
    A0,B0,C0=2*x*x+10*y*y,9*x+3*y,8*x+6*y
    candidates=[g for g in range(p) if (4*g*g+C0*g)%p==0]
    assert len(candidates)==2
    assert all((6*g*g+B0*g+A0)%p for g in candidates)
assert len(groups)==10 and len(cover)==13310
for pair in groups.values():
    (x,z),(w,y)=sorted(pair,reverse=True)
    assert x and z==w==0 and y==6*x%p
assert not cover & {key(v) for v in A}
assert not cover & coset(corner)
assert [i for i,v in enumerate(A) if key(v) in coset(corner)]==[0]
coverage_hash=sha256(repr(sorted(cover)).encode()).hexdigest()
assert coverage_hash=="c349ae94d09897a16bb48cbcef5b511dd98b900be3d3825562851ea842a0c21c"
reported=[s.split()[1] for s in motion_text.splitlines()
          if s.startswith("ACTUAL_KEY_SHA ")]
assert not reported or reported==[coverage_hash]
print("ORDINARY_KEYS",len(cover),coverage_hash,flush=True)

v0=data[0][1]
for y,r,w,digest in [
    (0,2,(2014385238081,333888775,62350240,21068215,8828075778),
     "6114825ed04758490d9b3ea5e65459e26c8a7696214e000e101d5d66bd4c08fd"),
    (9,8,(4047480295129,333888775,62350240,17188350,19110215822),
     "b30c4bd277e3cc5c7e0b96503217034517fda7b6808ecef66325e676bde8e73e"),
]:
    assert key(w)==key(v0)
    z=tuple((b-a)//p**4 for a,b in zip(v0,w))
    assert (z[1]+z[2]+2*z[3])%p==y
    _,coords,ff=out(w,True)
    assert [(i,c) for i,c in enumerate(ff) if c]==[(29,r*p**16)]
    cols=[tuple((a-b)%m//p**16 for a,b in zip(
        original(coords[:i]+(coords[i]+p**16,)+coords[i+1:],m),ff))
        for i in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[c//p**16 for c in ff])),33).rank==28
    assert sha256(repr(coords).encode()).hexdigest()==digest
    print("RAW_17_OBSTRUCTION",y,r,digest,flush=True)
