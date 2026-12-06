from functools import lru_cache
from hashlib import sha1, sha256
from itertools import product
from math import comb, prod
from pathlib import Path
import json
import sys

base = Path(sys.argv[1])
code = (base/"replay.py").read_bytes()
assert sha1(b"blob "+str(len(code)).encode()+b"\0"+code).hexdigest()==(
    "4c57415427658f58be4efb616a771a3ba3ca55af")
sys.path[:0] = [str(base),str(base/"frozen")]
import replay as r
for name,expected in r.INPUT_HASHES.items():
    assert sha256((base/"frozen"/name).read_bytes()).hexdigest()==expected
from ramified import residual,k
assert k==(1740,1722,1688,1362)

p = 11
cat = json.loads((base/"frozen"/"final_cpp_canonical.json").read_bytes())
x0 = tuple(t for row in cat[76][0] for t in row[1:])
assert x0[0]==1

def F(x,m):
    blocks = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,m,twist=1))+((x[0]-1)%m,)

R,x1 = r.initial_chart(F,x0)
assert R.pivots==list(range(25))
O = (0,)*7
out = (14,15,26,27,28,29,30,31)
rows = [i for i in range(33) if i not in out]

def digit(x,q):
    b = F(x,p*q)
    cols = [r.divide(tuple((a-c)%(p*q) for a,c in
                         zip(F(r.add(x,r.unit(32,j),q),p*q),b)),q)
            for j in range(32)]
    return b,cols

_,cols = digit(x0,p)
U = r.Frame([[cols[j][i] for j in range(25)] for i in rows],25)
assert U.rank==25
a202 = (1,29,23,72,42,4,55,66,4,52,5,82,90,106,66,55,
        84,94,13,93,24,51,66,55,25,87,86,50,101,73,66,55)
bad3 = (1,370,1211,611,471,829,682,990,1071,503,60,115,1157,
        931,528,704,1063,336,189,203,343,172,1254,1188,58,307,
        889,699,1267,106,44,99)
d = (-2,-4,4,-4,3,-2,4)

def raw(j,t,L):
    h = r.add(r.add(a202[25:],d,p*j),t,p*p)
    x = list(x0[:25])+[u%p**L for u in h]
    for i in range(1,L):
        m = p**i
        f = F(x,p*m)
        v = U.solve(r.negative(r.divide(tuple(f[k] for k in rows),m)))
        x[:25] = [(a+m*b)%p**L for a,b in zip(x[:25],v)]
    f = F(x,p**L)
    assert not any(f[i] for i in rows)
    return tuple(f[i] for i in out),tuple(x)

assert raw(0,O,2)[1]==a202
assert raw(1,O,2)[1]==tuple(x%p**2 for x in bad3)

def nodes(w,m):
    if not w:
        yield ()
        return
    for a in range(m//w[0]+1):
        for b in nodes(w[1:],m-a*w[0]):
            yield (a,*b)

C = {}
def ev(x):
    f = [0]*8
    for a,c in C.items():
        v = prod(comb(q,i) for q,i in zip(x,a))
        if v:
            f = [y+v*z for y,z in zip(f,c)]
    return tuple(y%p**6 for y in f)

for j,*t in sorted(nodes((1,2,2,2,2,2,2,2),5),key=sum):
    f,_ = raw(j,t,6)
    C[j,*t] = tuple((a-b)%p**6 for a,b in zip(f,ev((j,*t))))
assert len(C)==90 and all(c%p**4==0 for cs in C.values() for c in cs)

@lru_cache(None)
def G(j,t):
    return r.divide(ev((j,*t)),p**4)

A,B,E = (0,0,1,9,0,3,9),(1,0,0,3,5,4,2),(0,1,3,9,8,7,3)
def parameter(X):
    return tuple(((u-v)//p)%p for u,v in zip(X[25:],x1[25:]))

ledger = []
for j in range(p):
    X = raw(j,O,2)[1]
    param = parameter(X)
    assert X==tuple(u%p**2 for u in r.shift(x1,R.right,param,p))
    alpha,beta = param[:2]
    plane = r.add(r.add(A,B,alpha),E,beta)
    assert (param==tuple(u%p for u in plane))==(j==8)
    if j==8:
        assert (alpha,beta)==(2,8)

    P,m = r.interpolate(lambda t:G(j,t),7,2)
    T = r.constant_translation(P,7,m)
    D = T.right
    roots = list(r.axis_roots(P,m,7,T.pivots))
    N5 = len(roots)*p**(14+len(D))
    N6,ranks,control = 0,[],None
    for a in roots:
        H = r.Frame(r.jacobian(P,a,m),7)
        ranks.append(H.rank)
        def packet(z):
            t = r.shift(a,D,z)
            return r.matvec(H.left,r.divide(G(j,t),p))
        Q,k0 = r.interpolate(packet,len(D),2)
        if j!=8:
            assert set(Q)<={(0,)*len(D)}
        W = r.constant_translation(Q,len(D),k0)
        hits = list(r.axis_roots(Q,k0,len(D),W.pivots))
        N6 += len(hits)*p**(len(W.right)+21-H.rank)
        if hits and control is None:
            t = r.shift(a,D,hits[0])
            eta = H.solve(r.negative(r.divide(G(j,t),p)))
            control = r.add(t,eta,p)

    assert (N5,N6)==((p**20,2*p**23) if j==8 else
                     (p**18,p**21 if j==0 else 0))
    if j!=8:
        assert sorted(ranks)==[2]+[3]*10
    ledger.append((j,X,N5,N6))

    if j in (0,8):
        f,x = raw(j,control,6)
        assert not any(f) and len(F(x,p**6))==33 and not any(F(x,p**6))
        print("positive",j,x)
    if j==2:
        _,x = raw(j,roots[0],5)
        assert not any(F(x,p**5))
        b,J = digit(x,p**5)
        carry = r.divide(b,p**5)
        assert carry[28]==1 and all(c[28]==0 for c in J)
        assert r.Frame(list(zip(*J)),32).solve(r.negative(carry)) is None
        print("negative",j,carry,x)

assert len({row[1] for row in ledger})==11
digest = r.digest(ledger)
assert digest=="7d02ab63bf2056308268a8c40c56916dcb0416c07f1df1b83ba0882b62271a0b"
print("ledger",digest)

