from hashlib import sha256
from itertools import product
from pathlib import Path
from sys import argv
import json

path = Path(argv[1])

def checked(name, digest):
    data = (path / name).read_bytes()
    assert sha256(data).hexdigest() == digest
    return data

ns = {"__name__": "frozen"}
exec(checked("ramified.py",
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"), ns)
catalog = json.loads(checked("final_cpp_canonical.json",
    "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"))
p, residual, constants = (ns[k] for k in ("p", "residual", "k"))
seed = tuple(x for row in catalog[1][0] for x in row[1:])
assert p == 11 and seed[:3] == (0, 0, 1)

def F(x, m):
    blocks = [[constants[i], *x[8*i:8*i+8]] for i in range(4)]
    return tuple(residual(blocks, m, twist=1)) + ((x[2]-1) % m,)

def add(a, b, c):
    return tuple(x+c*y for x,y in zip(a,b))

def unit(n, j):
    return tuple(int(i==j) for i in range(n))

def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

def quo(v, q):
    assert all(x % q == 0 for x in v)
    return tuple(x//q for x in v)

def frame(A):
    m, n = len(A), len(A[0])
    R = [list(row)+[int(i==j) for j in range(m)] for i,row in enumerate(A)]
    pivots = []
    for j in range(n):
        i = len(pivots)
        t = next((t for t in range(i,m) if R[t][j] % p), None)
        if t is None:
            continue
        R[i], R[t] = R[t], R[i]
        a = pow(R[i][j], -1, p)
        R[i] = [a*x % p for x in R[i]]
        for t,row in enumerate(R):
            if t != i and row[j] % p:
                R[t] = [(x-row[j]*y) % p for x,y in zip(row,R[i])]
        pivots.append(j)
    def solve(b):
        c = [dot(row[n:], b) % p for row in R]
        if any(c[len(pivots):]):
            return None
        z = [0]*n
        for j,a in zip(pivots,c):
            z[j] = a
        return z
    return pivots, solve

def digit(x, level):
    q = p**level
    f = F(x,p*q)
    cols = [quo(tuple((b-a) % (p*q) for a,b in
                      zip(f,F(add(x,unit(32,j),q),p*q))),q)
            for j in range(32)]
    return cols, quo(f,q)

cols,_ = digit(seed,1)
J = list(zip(*cols))
pivots,_ = frame(J)
rows,_ = frame(cols)
free = [i for i in range(32) if i not in pivots]
out = [i for i in range(33) if i not in rows]
assert free == [27,28,29,30,31] and out == [14,15,28,29,30,31]
minor, regular = frame([[J[i][j] for j in pivots] for i in rows])
assert len(minor) == 27

def graph(h, level):
    x = list(seed)
    for j,t in zip(free,h):
        x[j] = t % p**level
    for d in range(1,level):
        q = p**d
        f = F(x,p*q)
        step = regular(quo(tuple(-f[i] for i in rows),q))
        for j,b in zip(pivots,step):
            x[j] = (x[j]+q*b) % p**level
    f = F(x,p**level)
    assert all(f[i]==0 for i in rows)
    return tuple(f[i] for i in out),tuple(x)

h = (3139,6292,1009,1001,2585)

def packet(u):
    f,x = graph(add(h,u,p**3),9)
    return quo(f[:2],p**6)+quo(f[2:],p**8),x

def coeff(f, n, m):
    C = f((0,)*n)
    E = [unit(n,j) for j in range(n)]
    U = [f(e) for e in E]
    diag = [tuple((a-2*b+c)*pow(2,-1,m) % m
                  for a,b,c in zip(f(add(e,e,1)),v,C))
            for e,v in zip(E,U)]
    L = [tuple((a-b-c) % m for a,b,c in zip(v,d,C))
         for v,d in zip(U,diag)]
    Q = {(i,j): tuple((a-b-c+d) % m for a,b,c,d in
                      zip(f(add(E[i],E[j],1)),U[i],U[j],C))
         for i in range(n) for j in range(i)}
    Q.update({(i,i):d for i,d in enumerate(diag)})
    def value(u):
        return tuple((C[k]+sum(x*l[k] for x,l in zip(u,L))+
                      sum(u[i]*u[j]*q[k] for (i,j),q in Q.items())) % m
                     for k in range(len(C)))
    def deriv(u):
        return [tuple((L[i][k]+sum(u[j]*Q[max(i,j),min(i,j)][k]*
                                    (1+(i==j)) for j in range(n))) % m
                      for k in range(len(C))) for i in range(n)]
    return value,deriv,C,L,Q

V,D,C,L,Q = coeff(lambda u:packet(u)[0],5,p**3)
assert not any(C[2:])
assert all(not any(v[2:]) for v in list(L)+list(Q.values()))
for u in product(range(3),repeat=5):
    if sum(u)>2:
        continue
    x,y,r,s,t = u
    X,Y = x-2*r-7*s-t, y-7*r-4*s-t
    ell = Y-2*X-9
    assert tuple(a % p for a in V(u)[:2]) == (
        ell*(7*(Y+1)+3*ell) % p, 2*ell**2 % p)

K,E,W = (2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)
Ey = unit(5,1)

def bind(u,r,s,t):
    return add(add(add(u,K,r),E,s),W,t)

def divided(u,k):
    return quo(V(u)[:2],p**k)

def step(a,b):
    return -a*pow(b,-1,p) % p

def original(u,level):
    _,x = packet(u)
    assert not any(F(x,p**level))
    return tuple(v % p**level for v in x)

def pairdot(cols,d):
    return tuple(dot(d,row) % p for row in zip(*cols))

regular_count = 0
reg_pos = None
for X in range(p):
    Y = (2*X+9) % p
    if Y==10:
        continue
    u0 = (X,Y,0,0,0)
    def c8(z):
        return tuple(a % p for a in divided(bind(u0,*z),1))
    _,_,c,l,q = coeff(c8,3,p)
    assert l[1][1]==0 and l[2][1]==7*l[0][1] % p
    for ij,v in q.items():
        assert v[1] == {(0,0):4,(2,0):1,(2,2):9}.get(ij,0)
    roots = [z for z in range(p) if (4*z*z+l[0][1]*z+c[1]) % p==0]
    assert len(roots)==2 and all((8*z+l[0][1]) % p for z in roots)
    regular_count += len(roots)*p**2
    if reg_pos is None:
        u = bind(u0,roots[0],0,0)
        h8,b8 = divided(u,1)
        assert b8 % p==0
        v = add((0,)*5,Ey,step(h8,7*(Y+1)))
        _,bc = divided(add(u,v,p),2)
        v = add(v,K,step(bc,8*roots[0]+l[0][1]))
        mid = add(u,v,p)
        hc,bc = divided(mid,2)
        assert bc==0
        reg_pos = original(add(mid,Ey,p**2*step(hc,7*(Y+1))),9)
assert regular_count==20*p**2

u0 = (6,10,0,0,0)
c8,_,c,l,q = coeff(lambda z:tuple(a % p for a in
                                   divided(bind(u0,*z),1)),3,p)
assert not any(l[1]) and all(not any(v) for ij,v in q.items() if 1 in ij)
assert [(r,t) for r,t in product(range(p),repeat=2)
        if not any(c8((r,0,t)))] == [(r,(3*r+7) % p) for r in range(p)]

counts = []
sing_pos = neg = None
for r in range(p):
    for s in range(3):
        u = bind(u0,r,s,(3*r+7) % p)
        hc,gamma = divided(u,2)
        J1 = [quo(col[:2],p) for col in D(u)]
        assert pairdot(J1,K)==(r,0)
        assert pairdot(J1,E)==(0,0)
        assert pairdot(J1,W)==(7*r % p,0)
        beta = J1[0][1] % p
        assert J1[1][1] % p==5*beta % p
        assert (beta**2-32*gamma) % p==(r*r+7) % p
        roots = [z for z in range(p) if (8*z*z+beta*z+gamma) % p==0]
        if s==0:
            counts.append(len(roots))
        if r==0 and s==0:
            assert not roots
            neg = original(u,8)
            jac,rhs = digit(neg,8)
            assert frame(list(zip(*jac)))[1]([-a for a in rhs]) is None
        if roots and sing_pos is None:
            assert r
            mid = add(u,(roots[0],0,0,0,0),p)
            h9,b9 = divided(mid,2)
            assert b9==0
            sing_pos = original(add(mid,K,p*step(h9,r)),9)

assert counts==[0,0,1,2,2,0,0,2,2,1,0]
f,parent = graph(h,3)
assert not any(f) and parent[-5:]==(477,968,1009,1001,1254)
assert all(tuple(a % p**3 for a in x)==parent for x in (reg_pos,sing_pos,neg))
N9reg = regular_count*p**22
N9sing = sum(counts)*p**4*p**20
assert (N9reg,N9sing)==(20*p**24,10*p**24)
print("parent",parent)
print("regular mod 11^9",reg_pos)
print("singular mod 11^9",sing_pos)
print("blocked mod 11^8",neg)
print("singular transverse root counts",counts)
print("N8, N9",31*p**21,N9reg+N9sing)

