import json, sys
from functools import lru_cache
from hashlib import sha1, sha256
from math import comb, prod
from pathlib import Path

base = Path(sys.argv[1])
src = (base/"replay.py").read_bytes()
assert sha1(b"blob "+str(len(src)).encode()+b"\0"+src).hexdigest()==(
    "4c57415427658f58be4efb616a771a3ba3ca55af")
sys.path[:0] = [str(base),str(base/"frozen")]
import replay as r
from ramified import residual,k

for name,h in r.INPUT_HASHES.items():
    assert sha256((base/"frozen"/name).read_bytes()).hexdigest()==h
assert k==(1740,1722,1688,1362)

p = 11
O = (0,)*7
cat = json.loads((base/"frozen"/"final_cpp_canonical.json").read_bytes())
x0 = tuple(t for row in cat[76][0] for t in row[1:])
assert x0[0]==1

def F(x,m):
    b = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(b,m,twist=1))+((x[0]-1)%m,)

def digit(x,q):
    f = F(x,p*q)
    cols = [r.divide(tuple((a-b)%(p*q) for a,b in
                         zip(F(r.add(x,r.unit(32,j),q),p*q),f)),q)
            for j in range(32)]
    return f,cols

R,x1 = r.initial_chart(F,x0)
assert R.pivots==list(range(25)) and x1[25:]==(10,9,6,2,7,0,0)
A,B,C,E = ((0,0,1,9,0,3,9),(1,0,0,3,5,4,2),
           (0,1,3,9,8,7,3),(7,7,3,0,6,3,-4))
assert r.Frame([B,C,E],7).rank==3
out = (14,15,26,27,28,29,30,31)
rows = [i for i in range(33) if i not in out]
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

def evaluate(poly,x,m):
    f = [0]*8
    for a,c in poly.items():
        v = prod(comb(q,j) for q,j in zip(x,a))
        if v:
            f = [y+v*z for y,z in zip(f,c)]
    return tuple(y%m for y in f)

jet = {}
for u,a,b,*t in sorted(nodes((1,1,1)+(2,)*7,6),key=sum):
    f,_ = raw((u,a,b),t,7)
    key = (u,a,b,*t)
    jet[key] = tuple((x-y)%p**7 for x,y in zip(f,evaluate(jet,key,p**7)))
assert len(jet)==693 and all(c%p**4==0 for v in jet.values() for c in v)

@lru_cache(None)
def specialize(z):
    D = {}
    for key,c in jet.items():
        v = prod(comb(x,i) for x,i in zip(z,key[:3]))
        if v:
            a = key[3:]
            D[a] = tuple((x+v*y)%p**3 for x,y in
                         zip(D.get(a,(0,)*8),r.divide(c,p**4)))
    return D

def G(z,t):
    return evaluate(specialize(z),t,p**3)

by_u = {
    1: [(0,3),(1,6),(4,1),(5,10),(10,3)],
    2: [(1,2),(3,3),(6,1),(8,1)],
    3: [(2,1),(4,5),(4,7),(10,1)],
    5: [(1,1),(1,8),(5,9),(10,6)],
    6: [(2,4),(10,6)],
    7: [(2,8),(4,1),(5,6),(8,2)],
    8: [(3,6),(10,5)],
    9: [(3,8),(5,3)],
    10: [(1,0),(4,9)],
}
parents = [(z,raw(z,O,2)[1]) for z in
           ((u,a,b) for u,pairs in by_u.items() for a,b in pairs)]
assert len({X for z,X in parents})==29
assert r.digest(parents)==(
    "a2be0240433a316fc21fa6995ddf5fb2429ce98fe1c5a72855da46c50f1371a8")
assert raw((1,0,0),O,2)[1]==(
    1,29,23,72,42,4,55,66,4,52,5,82,90,106,66,55,
    84,94,13,93,24,51,66,55,25,87,86,50,101,73,66,55)

def section(z):
    P,m = r.interpolate(lambda t:G(z,t),7,2)
    T = r.constant_translation(P,7,m)
    D = T.right
    assert D==[(4,8,5,10,1,0,0),(2,8,6,5,0,1,0),(3,8,3,5,0,0,1)]

    def old_carry(t):
        return r.divide(tuple(x%p**2 for x in G(z,t)),p)

    passing = []
    for a in r.axis_roots(P,m,7,T.pivots):
        J = r.Frame(r.jacobian(P,a,m),7)
        Q,_ = r.interpolate(
            lambda v:r.matvec(J.left,old_carry(r.shift(a,D,v))),3,2)
        if not Q:
            passing.append((a,J))
    (a,J), = passing
    assert J.rank==3
    assert tuple(map(tuple,J.left))==tuple(r.unit(8,i) for i in (1,4,5,6,7))

    def sect(v,w):
        t = r.shift(a,D,v)
        eta = J.solve(r.negative(old_carry(t)))
        return r.add(t,r.shift(eta,J.right,w),p)

    def gate(v,w):
        return r.matvec(J.left,r.divide(G(z,sect(v,w)),p**2))

    return J,sect,gate

record,packets,witnesses = [],[],[]
for z,X in parents:
    J,sect,gate = section(z)
    T,m = r.interpolate(lambda vw:gate(vw[:3],vw[3:]),7,4)
    assert m==5 and all(sum(e)<=1 for e in T)
    beta = tuple(T.get(O,(0,)*5))
    cols = [tuple(T.get(r.unit(7,i),(0,)*5)) for i in range(7)]
    assert all(not any(v[3:]) for v in cols)
    W = cols[5]
    assert W[1] and W[2:]==(0,0,0)
    assert cols[3:]==[tuple(k*x%p for x in W) for k in (2,2,1,1)]
    L = r.Frame(list(zip(*cols)),7)
    assert L.rank==3
    sol = L.solve(r.negative(beta))
    assert (sol is not None)==(beta[3:]==(0,0))
    n = p**22 if sol is not None else 0
    record.append((z,X,p if n else 0,n))
    packets.append((z,beta,cols))
    print("count",z,beta[3:],n)

    if sol is not None:
        t = sect(sol[:3],sol[3:])
        xi = J.solve(r.negative(r.divide(G(z,t),p**2)))
        f,x = raw(z,r.add(t,xi,p**2),7)
        assert not any(f) and len(F(x,p**7))==33 and not any(F(x,p**7))
        assert tuple(y%p**2 for y in x)==X
        witnesses.append((z,x))
        print("positive",z,x)

    if z in ((1,0,3),(1,4,1)):
        _,x = raw(z,sect((0,)*3,(0,)*4),6)
        assert not any(F(x,p**6)) and tuple(y%p**2 for y in x)==X
        f,J0 = digit(x,p**6)
        c = r.divide(f,p**6)
        row,want = (29,5) if z==(1,0,3) else (31,10)
        assert c[row]==want and all(v[row]==0 for v in J0)
        assert r.Frame(list(zip(*J0)),32).solve(r.negative(c)) is None
        print("blocked",z,row,want,x)

assert len(witnesses)==10 and sum(x[-1] for x in record)==10*p**22
assert r.digest(record)==(
    "5daea82cc6607fb9249e6058bb4eb87cd4121b04eb26892632a2a1f0a653321f")
assert r.digest(packets)==(
    "f223537d68627525bea6109a108e57daff35ba85767ec07189447cb5e988c8b3")
assert r.digest(witnesses)==(
    "5db9860d274f7396b5f66c2c1af13835bf9ef56f926fb84821dba5984a6a9466")

