import ast, json, sys
from functools import lru_cache
from hashlib import sha1, sha256
from itertools import product
from math import comb, prod
from pathlib import Path

base, old = map(Path, sys.argv[1:3])

def pin(data,h):
    assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==h

pin((base/"replay.py").read_bytes(),"4c57415427658f58be4efb616a771a3ba3ca55af")
pin((base/"sixth121.py").read_bytes(),"d688269f0d8f7d6806c74eb3afaa5960020d36df")
data = old.read_bytes()
pin(data,"52fcfbed273e6c644e9a56e38ca04c03d4725c99")
sys.path[:0] = [str(base),str(base/"frozen")]
import replay as r
import sixth121 as s
for name,h in r.INPUT_HASHES.items():
    assert sha256((base/"frozen"/name).read_bytes()).hexdigest()==h
from ramified import residual,k
assert k==(1740,1722,1688,1362)

p = 11
O = (0,)*7
cat = json.loads((base/"frozen"/"final_cpp_canonical.json").read_bytes())
x0 = tuple(t for row in cat[76][0] for t in row[1:])
assert x0[0]==1

def F(x,m):
    blocks = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,m,twist=1))+((x[0]-1)%m,)

R,x1 = r.initial_chart(F,x0)
assert R.pivots==list(range(25)) and x1[25:]==(10,9,6,2,7,0,0)
A,B,C = (0,0,1,9,0,3,9),(1,0,0,3,5,4,2),(0,1,3,9,8,7,3)
E = (7,7,3,0,6,3,-4)

def parent(t):
    return tuple(v%p**2 for v in r.shift(x1,R.right,t,p))

def coord(X):
    return tuple(((u-v)//p)%p for u,v in zip(X[25:],x1[25:]))

ledger = {}
for line in data.decode().splitlines():
    if line.startswith("parent "):
        q,a,b,X,L,n = ast.literal_eval(line[7:])
        assert X==parent(r.add(r.add(A,B,a),C,b)) and q==(b-3*a)%p
        assert X not in ledger
        ledger[X] = (a,b,q,L,n)

q1 = {parent(r.add(r.add(A,B,a),C,(3*a+1)%p)) for a in range(p)}
assert len(ledger)==121 and len(q1)==11
assert q1=={X for X,row in ledger.items() if row[2]==1}

good = (1,29,23,72,42,4,55,66,4,52,5,82,90,106,66,55,
        84,94,13,93,24,51,66,55,25,87,86,50,101,73,66,55)
bad3 = (1,370,1211,611,471,829,682,990,1071,503,60,115,1157,
        931,528,704,1063,336,189,203,343,172,1254,1188,58,307,
        889,699,1267,106,44,99)
bad = tuple(v%p**2 for v in bad3)
d = r.add(coord(bad),coord(good),-1)
line = [parent(r.add(coord(good),d,j)) for j in range(p)]
assert line[:2]==[good,bad]
assert {j for j,X in enumerate(line) if X in ledger}=={8}
assert ledger[line[8]][:3]==(2,8,2)
closed = ledger.keys() | set(line)
assert len(closed)==131
assert r.digest(sorted(closed))==(
    "5d2696bf0c6e722109fce618cafdbad4f33ee94dfc7842a72d599679ca43a340")

out = (14,15,26,27,28,29,30,31)
rows = [i for i in range(33) if i not in out]

def digit(x,q):
    f = F(x,p*q)
    cols = [r.divide(tuple((a-b)%(p*q) for a,b in
                           zip(F(r.add(x,r.unit(32,j),q),p*q),f)),q)
            for j in range(32)]
    return f,cols

_,cols = digit(x0,p)
U = r.Frame([[cols[j][i] for j in range(25)] for i in rows],25)
assert U.rank==25

def raw(z,t,L):
    u,a,b = z
    h = r.add(x1[25:],r.add(r.add(r.add(A,E,u),B,a),C,b),p)
    h = r.add(h,t,p*p)
    x = list(x0[:25])+[v%p**L for v in h]
    for i in range(1,L):
        q = p**i
        f = F(x,p*q)
        v = U.solve(r.negative(r.divide(tuple(f[k] for k in rows),q)))
        x[:25] = [(a+q*b)%p**L for a,b in zip(x[:25],v)]
    f = F(x,p**L)
    assert not any(f[i] for i in rows)
    return tuple(f[i] for i in out),tuple(x)

def nodes(w,m):
    if not w:
        yield ()
        return
    for a in range(m//w[0]+1):
        for b in nodes(w[1:],m-a*w[0]):
            yield (a,*b)

def evaluate(C,x,m):
    f = [0]*8
    for a,c in C.items():
        v = prod(comb(q,i) for q,i in zip(x,a))
        if v:
            f = [y+v*z for y,z in zip(f,c)]
    return tuple(y%m for y in f)

jet = {}
for u,a,b,*t in sorted(nodes((1,1,1)+(2,)*7,5),key=sum):
    f,_ = raw((u,a,b),t,6)
    key = (u,a,b,*t)
    jet[key] = tuple((a-b)%p**6 for a,b in zip(f,evaluate(jet,key,p**6)))
assert len(jet)==308 and all(c%p**4==0 for v in jet.values() for c in v)

@lru_cache(None)
def specialize(z):
    D = {}
    for key,c in jet.items():
        v = prod(comb(x,i) for x,i in zip(z,key[:3]))
        if v:
            a = key[3:]
            D[a] = tuple((x+v*y)%p**2 for x,y in
                         zip(D.get(a,(0,)*8),r.divide(c,p**4)))
    return D

def G(z,t):
    return evaluate(specialize(z),t,p**2)

def classify(z):
    P,m = r.interpolate(lambda t:G(z,t),7,2)
    T = r.constant_translation(P,7,m)
    D = T.right
    roots = list(r.axis_roots(P,m,7,T.pivots))
    assert len(D)==3 and len(roots)==11
    ranks,passers = [],[]
    for a in roots:
        H = r.Frame(r.jacobian(P,a,m),7)
        ranks.append(H.rank)
        def carry(w):
            return r.matvec(H.left,r.divide(G(z,r.shift(a,D,w)),p))
        Q,_ = r.interpolate(carry,3,2)
        assert set(Q)<={(0,0,0)}
        if not Q:
            assert H.rank==3
            passers.append((a,H))
    assert sorted(ranks)==[2]+[3]*10 and len(passers)<=1
    return len(passers)*p**21,roots,passers

records,live = [],[]
for u,a,b in product(range(1,p),range(p),range(p)):
    z = (u,a,b)
    f,X = raw(z,O,2)
    assert not any(f) and X not in ledger
    N6,_,_ = classify(z)
    records.append((z,X,p**18,N6))
    if N6:
        live.append((z,X,N6))
assert len({row[1] for row in records})==1210 and len(live)==30
assert r.digest(records)==(
    "59e9c3de74670678fde48e36b44dbafb63019d560dfb3a3f477cd723f36d674b")
assert r.digest(live)==(
    "eb4f48edee20880c31349a5ba55dc474fead7eeca64c6750bc8e7ff40b40bb11")

S = parent((4,7,1,0,8,10,1))
covered = {row[1] for row in records}
assert S not in covered|closed
assert r.fifth_count(F,R,S)==(1,p**18)
k0,rho,P0,L0 = s.normal_form(F,S,p)
assert (k0,rho)==(7,1)

def exceptional(t):
    return tuple((a+p*b)%p**2 for a,b in zip(s.peval(P0,t),s.peval(L0,t)))

bar,m = r.interpolate(exceptional,6,2)
T = r.constant_translation(bar,6,m)
a, = r.axis_roots(bar,m,6,T.pivots)
D = T.right
H = r.Frame(r.jacobian(bar,a,m),6)
assert len(D)==5 and H.rank==1
def carry(w):
    return r.matvec(H.left,r.divide(exceptional(r.shift(a,D,w)),p))
Q,m0 = r.interpolate(carry,5,3)
assert m0==6 and Q[(0,)*5][4:]==[4,6]
assert all(c[4:]==[0,0] for e,c in Q.items() if any(e))

if "--census" in sys.argv:
    n3,parents = r.canonical_parents(F,R,x1)
    rec = [(X,*r.fifth_count(F,R,X)) for X in parents]
    assert n3==1771561 and len(parents)==3761
    assert r.digest(parents)==r.EXPECTED[76][-2]
    assert r.digest(rec)==r.EXPECTED[76][-1]
    assert {X for X,rank,n in rec if n}==set(ledger)|covered|{S}

dead = {X for z,X,n5,n6 in records if not n6}
assert dead.intersection(line)=={line[j] for j in (1,2,3,4,5,6,7,9,10)}
new = (dead|{S})-closed
remain = [(z,X) for z,X,_ in live if X not in closed]
assert len(new)==1172 and len(remain)==29
assert r.digest(remain)==(
    "a2be0240433a316fc21fa6995ddf5fb2429ce98fe1c5a72855da46c50f1371a8")
print("new",len(new),"remaining",len(remain),[z for z,X in remain])

z = (2,1,2)
N,_,passing = classify(z)
assert N==p**21
(a,H), = passing
eta = H.solve(r.negative(r.divide(G(z,a),p)))
f,x = raw(z,r.add(a,eta,p),6)
assert not any(f) and len(F(x,p**6))==33 and not any(F(x,p**6))
print("positive",z,x)

z = (2,0,0)
N,roots,_ = classify(z)
assert N==0
f,x = raw(z,roots[0],5)
assert not any(f) and not any(F(x,p**5))
f,J = digit(x,p**5)
c = r.divide(f,p**5)
assert c[28]==6 and all(v[28]==0 for v in J)
assert r.Frame(list(zip(*J)),32).solve(r.negative(c)) is None
print("negative",z,c,x)

