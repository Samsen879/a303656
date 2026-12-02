from pathlib import Path
from hashlib import sha256
from itertools import product
from math import comb, prod, factorial
from collections import defaultdict
import sys

d = Path("a303656-codex-audit")
a = d/"evidence/771/rankzero_sixth.py"
b = d/"updates/wave-42/inputs/raw_k51.py"
assert sha256(a.read_bytes()).hexdigest()=="ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5"
assert sha256(b.read_bytes()).hexdigest()=="16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05"
sys.argv = [str(a), str(a.parent/"base205")]
sys.dont_write_bytecode = True
N, V = {}, {}
exec(a.read_text().split("    C = {}",1)[0]+"    return F,raw\n", N)
exec(b.read_text().split("from hashlib import sha256")[0], V)
F, raw = N["build"](14)
original = V["original"]
p, m = 11, 11**16
X = (194,110,18,3,5)
A = (
    (1298904049164,389286931,72695256,14234982,11083231),
    (1908469693082,230683475,43077910,8435562,207540767),
    (2665348428244,347824862,64952598,12716531,26981905),
    (224141161339,97419795,18172491,3540727,39103927),
    (566881034881,283631249,52966470,10365358,90686106),
    (1143754717420,170440787,31826021,6235496,118891932),
    (2627775407748,275163581,51384648,10057512,16268444),
    (2229511743631,316840898,59169249,11575567,53525070),
    (1760786503439,241189234,45040266,8814457,71148115),
    (2196984699048,349958268,65350908,12792200,60645799),
    (1293058481524,93545672,17467160,3422554,168405495),
)

def out(v, ambient=False):
    f,x = raw((1,47,9,0),v,16)
    if ambient:
        ff = tuple(original(x,m))
        assert ff == F(x,m)
        assert tuple(ff[j] for j in (14,15,28,29,30,31)) == f
        return f,x,ff
    return f

def sub(e):
    return product(*(range(t+1) for t in e))

def falling(k):
    a = [1]
    for j in range(k):
        a = [v-j*u for v,u in zip([0]+a,a+[0])]
    return [x*pow(factorial(k),-1,m)%m for x in a]

I = sorted((e for e in product(range(6),repeat=5) if sum(e)<=5),
           key=lambda e:(sum(e),e))
B = {}
C = defaultdict(lambda:[0]*6)
J = [falling(k) for k in range(6)]
for e in I:
    f = list(out(tuple(x+p*t for x,t in zip(X,e))))
    for h in sub(e):
        if h != e:
            k = prod(comb(t,u) for t,u in zip(e,h))
            f = [x-k*y for x,y in zip(f,B[h])]
    B[e] = tuple(x%m for x in f)
    for h in sub(e):
        k = prod(J[t][u] for t,u in zip(e,h))
        C[h] = [(x+k*y)%m for x,y in zip(C[h],B[e])]
assert len(C)==252
assert sha256(repr(sorted(C.items())).encode()).hexdigest()=="116049bf75db0a17c0ac50156d2d2d18bf71c9f542659451e0acae41dfed2f0f"

def ev(D,z):
    return tuple(sum(f[j]*prod(t**h for t,h in zip(z,e))
                     for e,f in D.items())%m for j in range(6))

def u(v):
    assert all((a-b)%p==0 for a,b in zip(v,X))
    return tuple((a-b)//p for a,b in zip(v,X))

def jet(U,a):
    D = defaultdict(lambda:[0]*6)
    for e,f in C.items():
        for h in sub(e):
            k = p**((a-1)*sum(h))*prod(
                comb(t,i)*w**(t-i) for t,i,w in zip(e,h,U))
            D[h] = [(x+y*k)%m for x,y in zip(D[h],f)]
    return D

def add(*terms, mod=p*p):
    f = defaultdict(int)
    for scale,g in terms:
        for e,v in g.items():
            f[e] = (f[e]+scale*v)%mod
    return {e:v for e,v in f.items() if v}

def mul(f,g,mod=p*p):
    h = defaultdict(int)
    for e,v in f.items():
        for a,c in g.items():
            k = tuple(x+y for x,y in zip(e,a))
            h[k] = (h[k]+v*c)%mod
    return {e:v for e,v in h.items() if v}

def comp(f,z,mod=p*p):
    n = len(next(k for g in z for k in g))
    h = {}
    for e,v in f.items():
        r = {(0,)*n:v}
        for g,k in zip(z,e):
            for _ in range(k):
                r = mul(r,g,mod)
        h = add((1,h),(1,r),mod=mod)
    return h

def hom(D,j,k,b):
    assert all(f[j]%p**b==0 for e,f in D.items() if sum(e)==k)
    return {e:f[j]//p**b for e,f in D.items() if sum(e)==k and f[j]}

def units(n):
    return [tuple(int(i==j) for i in range(n)) for j in range(n)]

e5, e3 = units(5), units(3)
L0 = (5,5,3,7,10)
L1 = (6,6,8,4,8)
line0,line1 = (4,5,1,5,10),(4,7,6,10,0)
q5 = hom(C,2,5,15)
assert comp(q5,[{(0,):a,(1,):b} for a,b in zip(line0,line1)],p) == {
    (0,):1,(1,):2,(2,):9,(3,):6,(4,):7}
mus = (0,0,3,7,1,5,10,6,8,1,0)
fifths = (1,3,3,3,8,4,2,5,8,9,9)
REF = None
for s,v in enumerate(A):
    U = u(v)
    assert tuple(t%p for t in U)==tuple((a+s*b)%p for a,b in zip(line0,line1))
    D = jet(U,4)
    assert all(not any(f) for e,f in D.items() if sum(e)>=3)
    assert all(not any(f[4:]) for f in D.values())
    assert not any(D[(0,)*5][2:])
    assert all(f%p**15==0 for f in D[(0,)*5])
    assert all(f[0]%p**9==0 and (f[1]-6*p*f[0])%p**11==0
               for f in D.values())
    A0 = tuple(D[e][0]//p**9%(p*p) for e in e5)
    B0 = tuple((D[e][1]-6*p*D[e][0])%m//p**11%(p*p) for e in e5)
    assert A0==(16,38,102,117,65)
    assert B0==tuple((a+p*s*b)%(p*p) for a,b in
                     zip((116,28,8,103,41),(4,4,9,10,8)))
    assert all(f[0]%p**11==0 and (f[1]-6*p*f[0])%p**12==0
               for e,f in D.items() if sum(e)==2)
    H = {e:(f[1]-6*p*f[0])%m//p**12%p
         for e,f in D.items() if sum(e)==2}
    Q,R,L = hom(D,2,2,14),hom(D,3,2,15),hom(D,2,1,15)
    assert not hom(D,3,1,15)
    if REF is None:
        REF = Q,R,H
    assert (Q,R,H)==REF
    inv = pow(A0[0]*B0[4]-A0[4]*B0[0],-1,p*p)

    def solve(a,b):
        return ((a*B0[4]-b*A0[4])*inv%(p*p),
                (A0[0]*b-B0[0]*a)*inv%(p*p))

    z = [{},*({e:1} for e in e3),{}]
    for j,e in enumerate(e3,1):
        z[0][e],z[4][e] = solve(-A0[j],-B0[j])
    h = comp(H,z,p)
    i,j = solve(0,1)
    z[0],z[4] = add((1,z[0]),(-p*i,h)),add((1,z[4]),(-p*j,h))
    E = add((1,comp(Q,z)),(p,comp(L,z,p)))
    g = dict(zip(e3,(1,1,2)))
    assert comp(R,z,p)=={e:6*c%p for e,c in mul(g,g,p).items()}
    change = ({(1,0,0):1},{(1,0,0):-1,(0,1,0):-2,(0,0,1):1},{(0,1,0):1})
    delta = add((1,comp(E,change)),(-4,{(0,0,2):1}))
    mu = (10*L.get(e5[0],0)+L.get(e5[1],0))%p
    assert mu==mus[s]
    assert delta=={e:p*c for e,c in {
        (0,0,1):mu,(1,0,1):4,(0,1,1):10,(0,0,2):7,(0,0,3):4}.items() if c}
    assert sum(c*prod(t**k for t,k in zip(U,e))
               for e,c in q5.items())%p==fifths[s]
    assert out(v,True)[0]==ev(C,U)
    assert all(not any(f[2:]) for f in jet(U,5).values())
    print(s,mu,fifths[s])

def verify(v,t):
    D = jet(u(v),4)
    z = [0,*t,0]
    for e in range(7):
        f = ev(D,z)
        a = -f[0]//p**(9+e)%p
        if e < 5:
            b = -(((f[1]-6*p*f[0])%m)//p**(11+e))%p
            i,j = (8*a-10*b)*6%p,(5*b-6*a)*6%p
        else:
            i,j = a*9%p,0
        z[0] += p**e*i
        z[4] += p**e*j
    w = tuple(a+p**4*b for a,b in zip(v,z))
    f,x,ff = out(w,True)
    assert f==ev(D,z) and f[:2]==(0,0)
    return w,x,ff

for i in (0,2):
    for t in ((1,-1,0),(1,0,0)):
        w,x,f = verify(A[i],t)
        assert tuple((j,c//p**14) for j,c in enumerate(f) if c)==(
            () if t[1] else ((28,48 if i==0 else 81),(29,66)))
        print("raw",i,t,sha256(repr(x).encode()).hexdigest())

w,x,f = verify(A[0],(p,0,0))
assert not any(f) and all((a-b)%p**5==0 for a,b in zip(A[0],w))
L = hom(jet(u(w),4),2,1,15)
assert (10*L.get(e5[0],0)+L.get(e5[1],0))%p==8

_,x,ff = out(A[0],True)
assert [(i,c//p**15) for i,c in enumerate(ff) if c]==[(14,7),(15,8)]
cols = [tuple((a-b)%m//p**15 for a,b in
              zip(original(x[:i]+(x[i]+p**15,)+x[i+1:],m),ff))
        for i in range(32)]
Frame = N["r"].Frame
assert Frame(list(zip(*cols)),32).rank==27
assert Frame(list(zip(*cols,[c//p**15 for c in ff])),33).rank==28
print("strict",sha256(repr(x).encode()).hexdigest())
