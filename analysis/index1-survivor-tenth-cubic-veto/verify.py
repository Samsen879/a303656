from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb, prod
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
assert p == 11 and seed[:3] == (0,0,1)

def F(x, m):
    blocks = [[constants[i], *x[8*i:8*i+8]] for i in range(4)]
    return tuple(residual(blocks,m,twist=1))+((x[2]-1) % m,)

def add(a,b,c):
    return tuple(x+c*y for x,y in zip(a,b))

def unit(n,j):
    return tuple(int(i==j) for i in range(n))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def quo(v,q):
    assert all(x % q == 0 for x in v)
    return tuple(x//q for x in v)

def frame(A):
    m,n = len(A),len(A[0])
    R = [list(row)+[int(i==j) for j in range(m)] for i,row in enumerate(A)]
    pivots = []
    for j in range(n):
        i = len(pivots)
        t = next((t for t in range(i,m) if R[t][j] % p), None)
        if t is None:
            continue
        R[i],R[t] = R[t],R[i]
        a = pow(R[i][j],-1,p)
        R[i] = [a*x % p for x in R[i]]
        for t,row in enumerate(R):
            if t != i and row[j] % p:
                R[t] = [(x-row[j]*y) % p for x,y in zip(row,R[i])]
        pivots.append(j)
    def solve(b):
        c = [dot(row[n:],b) % p for row in R]
        if any(c[len(pivots):]):
            return None
        z = [0]*n
        for j,a in zip(pivots,c):
            z[j] = a
        return z
    return pivots,solve

def digit(x,level):
    q = p**level
    f = F(x,p*q)
    cols = [quo(tuple((b-a) % (p*q) for a,b in
                      zip(f,F(add(x,unit(32,j),q),p*q))),q)
            for j in range(32)]
    return cols,quo(f,q)

cols,_ = digit(seed,1)
J = list(zip(*cols))
pivots,_ = frame(J)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in pivots]
out = [i for i in range(33) if i not in rows]
assert free==[27,28,29,30,31] and out==[14,15,28,29,30,31]
minor,regular = frame([[J[i][j] for j in pivots] for i in rows])
assert len(minor)==27

def graph(h,level):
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

@lru_cache(None)
def packet(u):
    f,x = graph(add(h,u,p**3),10)
    return quo(f[:2],p**6)+quo(f[2:],p**9),x

def samples(n,d):
    return [v for v in product(range(d+1),repeat=n) if sum(v)<=d]

C = {}
def val(u):
    result = [0]*6
    for a,c in C.items():
        k = prod(comb(x,y) for x,y in zip(u,a))
        result = [x+k*y for x,y in zip(result,c)]
    return tuple(x % (p**4 if i<2 else p) for i,x in enumerate(result))

nodes = sorted(samples(5,3),key=sum)
assert len(nodes)==56
for a in nodes:
    f,_ = packet(a)
    C[a] = tuple((x-y) % (p**4 if i<2 else p)
                 for i,(x,y) in enumerate(zip(f,val(a))))
assert all(not any(c[4:]) for c in C.values())
assert C[(3,0,0,0,0)][3]==1

K,E,W = (2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)
ex,zero = unit(5,0),(0,)*5

def bind(u,r,s,t):
    return add(add(add(u,K,r),E,s),W,t)

def step(x,a):
    return -x*pow(a,-1,p) % p

def div(u,k):
    return quo(val(u)[:2],p**k)

for u in samples(5,2):
    x,y,r,s,t = u
    X,Y = x-2*r-7*s-t,y-7*r-4*s-t
    ell = Y-2*X-9
    assert tuple(i % p for i in val(u)[:2]) == (
        ell*(7*(Y+1)+3*ell) % p,2*ell**2 % p)
for X in range(p):
    Y = (2*X+9) % p
    for r,s,t in samples(3,3):
        u = bind((X,Y,0,0,0),r,s,t)
        z = X+r+7*t
        assert val(u)[3]==z**3 % p
        if r+s+t<=2:
            assert div(u,1)[1] % p==(4*z*z-(Y+1)**2) % p

head = (6,10,0,0,0)
for r in range(p):
    for s in range(4):
        u = bind(head,r,s,(3*r+7) % p)
        assert val(u)[2:]==(0,0,0,0)
        div(u,2)

def c9(u,v):
    return tuple(x % p for x in div(add(u,v,p),2))

def descend(u,lam,r,q,j,l):
    v = bind((lam+6*q,q,0,0,0),0,j,l)
    H,B = c9(u,v)
    assert B==0
    return add(v,K,step(H,r))

def c10(u,v):
    return div(add(u,v,p),3)

def original(u,level):
    _,x = packet(u)
    assert not any(F(x,p**level))
    return tuple(a % p**level for a in x)

simple = double = None
types = [0,0,0]
for r,s in product(range(p),repeat=2):
    u = bind(head,r,s,(3*r+7) % p)
    gamma = c9(u,zero)[1]
    beta = (c9(u,ex)[1]-gamma-8) % p
    for v in samples(5,2):
        x,y,R,S,T = v
        lam = x+5*y-4*R-27*S-6*T
        assert c9(u,v)[1]==(8*lam*lam+beta*lam+gamma) % p
    for v in [zero]+[unit(5,j) for j in range(5)]:
        for k,slope in ((K,r),(E,0),(W,7*r)):
            assert (c9(u,add(v,k,1))[0]-c9(u,v)[0]) % p==slope % p
    assert (beta*beta-32*gamma) % p==(r*r+7) % p
    roots = [z for z in range(p) if (8*z*z+beta*z+gamma) % p==0]
    types[len(roots)] += 1
    for lam in roots:
        assert r
        if (16*lam+beta) % p:
            if simple is None:
                v = descend(u,lam,r,0,0,0)
                mid,f = add(u,v,p),c10(u,v)
                cc = [tuple((b-a) % p for a,b in
                            zip(f,div(add(mid,k,p**2),3))) for k in (K,ex)]
                pp,solve = frame(list(zip(*cc)))
                assert len(pp)==2
                z = solve([-a for a in f])
                uu = add(add(mid,K,p**2*z[0]),ex,p**2*z[1])
                simple = original(uu,10)
                print("simple section",r,s,lam,uu)
            continue
        assert r in (2,9)
        slope = 5 if r==2 else -5
        def carry(q,j,l):
            return c10(u,descend(u,lam,r,q,j,l))[1]
        for q,j,l in samples(3,4):
            assert carry(q,j,l)==(carry(q,0,0)+slope*l) % p
        if double is None:
            l = step(carry(0,0,0),slope)
            v = descend(u,lam,r,0,0,l)
            H,B = c10(u,v)
            assert B==0
            uu = add(add(u,v,p),K,p**2*step(H,r))
            double = original(uu,10)
            print("double section",r,s,lam,uu)

assert types==[55,22,44]
# Reconstruct the previous regular ninth-layer witness.
ninthfree = (162859,1909622,80869,1001,2585)
u = quo(tuple(x-y for x,y in zip(ninthfree,h)),p**3)
assert val(u)[2:]==(4,4,0,0)
bad = original(u,9)
jac,rhs = digit(bad,9)
assert frame(list(zip(*jac)))[1]([-a for a in rhs]) is None
f,parent = graph(h,3)
assert not any(f) and parent[-5:]==(477,968,1009,1001,1254)
assert all(tuple(a % p**3 for a in x)==parent for x in (simple,double,bad))
print("regular veto",val(u)[2:])
print("simple original root",simple)
print("double original root",double)
print("N10",10*p**27)

