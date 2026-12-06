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

p = 11
O,Z = (0,)*7,(0,)*4
assert k==(1740,1722,1688,1362)
cat = json.loads((base/"frozen"/"final_cpp_canonical.json").read_bytes())
x0 = tuple(t for row in cat[76][0] for t in row[1:])
assert x0[0]==1

def F(x,m):
    b = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(b,m,twist=1))+((x[0]-1)%m,)

def digit(x,q):
    f = F(x,p*q)
    columns = [
        r.divide(tuple((a-b)%(p*q) for a,b in
                       zip(F(r.add(x,r.unit(32,j),q),p*q),f)),q)
        for j in range(32)
    ]
    return f,columns

R,x1 = r.initial_chart(F,x0)
assert R.pivots==list(range(25)) and x1[25:]==(10,9,6,2,7,0,0)
A,B,C,E = ((0,0,1,9,0,3,9),(1,0,0,3,5,4,2),
           (0,1,3,9,8,7,3),(7,7,3,0,6,3,-4))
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
        v = U.solve(r.negative(r.divide(tuple(f[j] for j in rows),q)))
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

def ev(poly,x,n):
    f = [0]*n
    for a,c in poly.items():
        v = prod(comb(q,j) for q,j in zip(x,a))
        if v:
            f = [y+v*z for y,z in zip(f,c)]
    return tuple(f)

jet = {}
for u,a,b,*t in sorted(nodes((1,1,1)+(2,)*7,7),key=sum):
    f,_ = raw((u,a,b),t,8)
    key = (u,a,b,*t)
    jet[key] = tuple((x-y)%p**8 for x,y in zip(f,ev(jet,key,8)))
assert len(jet)==1408 and all(c%p**4==0 for v in jet.values() for c in v)

@lru_cache(None)
def specialize(z):
    D = {}
    for key,c in jet.items():
        v = prod(comb(x,i) for x,i in zip(z,key[:3]))
        if v:
            a = key[3:]
            D[a] = tuple((x+v*y)%p**4 for x,y in
                         zip(D.get(a,(0,)*8),r.divide(c,p**4)))
    return D

def G(z,t):
    return tuple(x%p**4 for x in ev(specialize(z),t,8))

def lift_poly(fun,d,degree):
    C = {}
    n = len(fun((0,)*d))
    for a in sorted(nodes((1,)*d,degree),key=sum):
        C[a] = tuple((x-y)%p for x,y in zip(fun(a),ev(C,a,n)))
    return lambda x:ev(C,x,n)

def quot(z,t,e):
    return r.divide(tuple(x%p**(e+1) for x in G(z,t)),p**e)

def setup(z):
    P,m = r.interpolate(lambda t:G(z,t),7,2)
    T = r.constant_translation(P,7,m)
    D = T.right
    assert D==[(4,8,5,10,1,0,0),(2,8,6,5,0,1,0),(3,8,3,5,0,0,1)]
    passing = []
    for c in r.axis_roots(P,m,7,T.pivots):
        J = r.Frame(r.jacobian(P,c,m),7)
        Q,_ = r.interpolate(
            lambda v:r.matvec(J.left,quot(z,r.shift(c,D,v),1)),3,2)
        if not Q:
            passing.append((c,J))
    (c,J), = passing
    assert J.rank==3
    assert tuple(map(tuple,J.left))==tuple(r.unit(8,i) for i in (1,4,5,6,7))

    eta = lift_poly(lambda v:J.solve(r.negative(quot(z,r.shift(c,D,v),1))),3,2)
    def lower(v,w):
        return r.add(r.shift(c,D,v),r.shift(eta(v),J.right,w),p)

    T,m = r.interpolate(
        lambda vw:r.matvec(J.left,quot(z,lower(vw[:3],vw[3:]),2)),7,4)
    assert m==5 and all(sum(e)<=1 for e in T)
    beta = tuple(T.get(O,(0,)*5))
    cols = [tuple(T.get(r.unit(7,j),(0,)*5)) for j in range(7)]
    L = r.Frame(list(zip(*cols)),7)
    sol = L.solve(r.negative(beta))
    assert L.rank==3 and sol is not None

    def t6(q):
        vw = r.shift(sol,L.right,q)
        return lower(vw[:3],vw[3:])

    xi = lift_poly(lambda q:J.solve(r.negative(quot(z,t6(q),2))),4,4)

    def t7(q,s):
        return r.add(t6(q),r.shift(xi(q),J.right,s),p**2)

    def gate(q,s):
        return r.matvec(J.left,quot(z,t7(q,s),3))

    return J,t7,gate,beta,cols

live = [(1,0,3),(1,1,6),(2,1,2),(2,8,1),(3,2,1),(3,4,7),
        (5,1,1),(5,10,6),(8,3,6),(8,10,5)]
parents = [(z,raw(z,O,2)[1]) for z in live]
assert len({X for z,X in parents})==10
assert r.digest(parents)==(
    "3fa76512225e68040d180053ae9480bd421f9d88ec6d9e4f8df71c33c8b3507a")
rows7,ledger,witnesses,certificates = [],[],[],[]
ell = (1,1,6,6)

for z,X in parents:
    J,t7,gate,beta,cols = setup(z)
    rows7.append((z,beta,cols))
    Q,m = r.interpolate(lambda q:gate(q,Z),4,6)
    assert m==5 and all(c[3:]==[0,0] for c in Q.values())
    W = []
    for i in range(4):
        V,_ = r.interpolate(lambda q:tuple((a-b)%p for a,b in
            zip(gate(q,r.unit(4,i)),gate(q,Z))),4,2)
        assert set(V)=={Z}
        W.append(tuple(V[Z]))
    assert W[2][1] and W[2][2:]==(0,0,0)
    assert W==[tuple(k*a%p for a in W[2]) for k in (2,2,1,1)]
    M = r.Frame(list(zip(*W)),4)
    assert M.rank==1 and tuple(M.left[1])==r.unit(5,2)
    P = {e:r.matvec(M.left,c) for e,c in Q.items()}
    assert all(c[2:]==(0,0) for c in P.values())

    b0 = P.get(Z,(0,)*4)
    la = [P.get(r.unit(4,i),(0,)*4)[0] for i in range(4)]
    lb = [P.get(r.unit(4,i),(0,)*4)[1] for i in range(4)]
    mu = P.get((2,0,0,0),(0,)*4)[0]
    for e in set(P)|set(r.indices(4,2)):
        h = 0
        if sum(e)==2:
            i,j = [i for i in range(4) for _ in range(e[i])]
            h = mu*ell[i]*ell[j]*(1 if i==j else 2)%p
        if sum(e)>=2:
            assert P.get(e,(0,)*4)==(h,0,0,0)

    N = r.Frame([la,lb]+([ell] if mu else []),4)
    assert N.rank==(3 if mu else 2)
    q = N.solve(r.negative(b0[:2])+((0,) if mu else ()))
    s = M.solve(r.negative(gate(q,Z)))
    assert not any(gate(q,s))
    t = t7(q,s)
    eta = J.solve(r.negative(quot(z,t,3)))
    f,x = raw(z,r.add(t,eta,p**3),8)
    assert not any(f) and len(F(x,p**8))==33 and not any(F(x,p**8))
    assert tuple(v%p**2 for v in x)==X
    ledger.append((z,X,p**23))
    witnesses.append((z,x))
    certificates.append((z,mu,b0[:2],la,lb,W[2]))
    print("positive",z,x)

    if z in ((1,0,3),(1,1,6)):
        _,y = raw(z,t7(Z,Z),7)
        assert not any(F(y,p**7)) and tuple(v%p**2 for v in y)==X
        f,A0 = digit(y,p**7)
        c = r.divide(f,p**7)
        assert c[29]=={(1,0,3):5,(1,1,6):2}[z]
        assert all(v[29]==0 for v in A0)
        assert r.Frame(list(zip(*A0)),32).solve(r.negative(c)) is None
        print("negative",z,c[29],y)

assert r.digest(rows7)==(
    "c1b67e5ce910b69e41d7176cde6cb4c139ca0fd50fc080ccd47411629bcbdab3")
assert r.digest(ledger)==(
    "8acbc65c81d77980f0a34cd337695c83f47ca1ae91fd99a85c7f47f3cf223ba2")
assert r.digest(witnesses)==(
    "d6098a951d1d7793394176f645ffc9f4367e80166f54d78a5bf22f4dac4d6229")
assert r.digest(certificates)==(
    "758da5d018693b4d5136ce61e401fe6f2a3520518d7deccd9d03e5c0e1f3d4c7")
print("N8",sum(row[-1] for row in ledger))

