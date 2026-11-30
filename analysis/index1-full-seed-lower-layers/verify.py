from hashlib import sha256
from itertools import product
from math import comb,prod
from pathlib import Path
from sys import argv
import json

root = Path(argv[1])

def checked(name,digest):
    data = (root/name).read_bytes()
    assert sha256(data).hexdigest()==digest
    return data

ns = {"__name__":"frozen"}
exec(checked("ramified.py",
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"),ns)
cat = json.loads(checked("final_cpp_canonical.json",
    "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"))
p,residual,constants = (ns[k] for k in ("p","residual","k"))
seed = tuple(x for row in cat[1][0] for x in row[1:])
assert p==11 and seed[:3]==(0,0,1)

def F(x,m):
    blocks = [[constants[i],*x[8*i:8*i+8]] for i in range(4)]
    return tuple(residual(blocks,m,twist=1))+((x[2]-1)%m,)

def add(a,b,c):
    return tuple(x+c*y for x,y in zip(a,b))

def unit(n,j):
    return tuple(int(i==j) for i in range(n))

def quo(v,q):
    assert all(x%q==0 for x in v)
    return tuple(x//q for x in v)

def frame(A):
    m,n = len(A),len(A[0])
    R = [list(row)+list(unit(m,i)) for i,row in enumerate(A)]
    piv = []
    for j in range(n):
        i = len(piv)
        k = next((k for k in range(i,m) if R[k][j]%p),None)
        if k is None:
            continue
        R[i],R[k] = R[k],R[i]
        a = pow(R[i][j],-1,p)
        R[i] = [a*x%p for x in R[i]]
        for k,row in enumerate(R):
            if k!=i and row[j]%p:
                R[k] = [(x-row[j]*y)%p for x,y in zip(row,R[i])]
        piv.append(j)
    def solve(b):
        c = [sum(x*y for x,y in zip(row[n:],b))%p for row in R]
        if any(c[len(piv):]):
            return None
        z = [0]*n
        for j,a in zip(piv,c):
            z[j] = a
        return z
    return piv,solve

def digit(x,L):
    q = p**L
    f = F(x,p*q)
    cols = [quo(tuple((b-a)%(p*q) for a,b in
                      zip(f,F(add(x,unit(32,j),q),p*q))),q)
            for j in range(32)]
    return cols,quo(f,q)

cols,_ = digit(seed,1)
J = list(zip(*cols))
piv,_ = frame(J)
rows,_ = frame(cols)
free = [j for j in range(32) if j not in piv]
out = [j for j in range(33) if j not in rows]
assert free==[27,28,29,30,31] and out==[14,15,28,29,30,31]
minor,regular = frame([[J[i][j] for j in piv] for i in rows])
assert len(minor)==27

h2 = (114,0,41,33,44)

def raw(t,L):
    h = add(h2,t,p)
    x = list(seed)
    for j,a in zip(free,h):
        x[j] = a%p**L
    for d in range(1,L):
        q = p**d
        f = F(x,p*q)
        step = regular(quo(tuple(-f[i] for i in rows),q))
        for j,b in zip(piv,step):
            x[j] = (x[j]+q*b)%p**L
    f = F(x,p**L)
    assert all(f[i]==0 for i in rows)
    return tuple(f[i] for i in out),tuple(x)

def nodes(weights,M):
    if not weights:
        yield ()
        return
    w,*ws = weights
    for a in range(M//w+1):
        for tail in nodes(ws,M-a*w):
            yield (a,*tail)

C = {}

def val(t):
    f = [0]*6
    for a,c in C.items():
        k = prod(comb(x,y) for x,y in zip(t,a))
        if k:
            f = [x+k*y for x,y in zip(f,c)]
    return tuple(x%p**4 for x in f)

for t in sorted(nodes((1,)*5,3),key=sum):
    f,_ = raw(t,4)
    C[t] = tuple((x-y)%p**4 for x,y in zip(f,val(t)))
assert len(C)==56
assert all(all(x%p**2==0 for x in c[:2]) and
           all(x%p**3==0 for x in c[2:]) for c in C.values())

K,E,W = (2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)
D,Z = add(K,W,3),(0,)*5

def bind(X,Y,r=0,s=0,t=0):
    return add(add(add((X,Y,0,0,0),K,r),E,s),W,t)

for X,Y,r,s,t in nodes((1,)*5,2):
    L = Y-2*X
    f = val(bind(X,Y,r,s,t))
    assert tuple(x//p**2%p for x in f[:2]) == (
        L*(3*X+10*L)%p,2*L**2%p)
for X,r,s,t in nodes((1,)*4,3):
    f = quo(val(bind(X,2*X,r,s,t)),p**3)
    assert f[3:] == ((X+r+7*t)**3%p,0,0)
for X,s,t in nodes((1,)*3,3):
    f = quo(val(bind(X,2*X,10*X+4*t,s,t)),p**3)
    A = X*(4*X**2+2*X*s+2*X*t-4*X-2*s**2+2*s*t+3*s-5*t**2-4*t+5)
    assert f == (A%p,X**2*(7-t)%p,0,0,0,0)

def rankzero(a,b,u):
    return add(add(add(Z,D,a),E,b),u,p)

for a,b,X,Y,r,s,t in nodes((1,1,2,2,2,2,2),4):
    f,_ = raw(rankzero(a,b,bind(X,Y,r,s,t)),5)
    assert quo(f,p**4)[2:] == (2*a**3*(a-6)%p,0,0,0)
for b,X,Y,r,s,t in nodes((1,2,2,2,2,2),4):
    u = bind(X,Y,r,s,t)
    alpha,beta = 9+6*b+3*b*b,9+3*b*b
    ell = Y-beta-2*(X-alpha)
    f = quo(raw(rankzero(0,b,u),5)[0],p**4)
    assert f[:2] == (ell*(3*(X-alpha)+10*ell)%p,2*ell**2%p)
    ell = Y-2*X-(5+9*b+8*b*b)
    f = quo(raw(rankzero(6,b,u),5)[0],p**4)
    c = quo(raw(rankzero(6,b,bind(X,Y)),5)[0],p**4)
    assert f[1]==2*ell**2%p and (f[0]-c[0])%p==(-5*r-2*t)%p

def control(t,L,blocked=None):
    f,x = raw(t,L)
    assert not any(f) and not any(F(x,p**L))
    if blocked is not None:
        row,value = blocked
        cols,c = digit(x,L)
        assert c[row]==value
        assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print(L,blocked,"head",tuple(a%p**2 for a in x[-5:]),"root",x)

control(bind(1,0),2,(14,1))
control(bind(1,2),3,(29,1))
t = bind(1,2,5,0,7)
d = -quo(val(t),p**3)[0]*pow(3,-1,p)%p
control(add(t,unit(5,1),p*d),4)
control(rankzero(1,0,Z),4,(28,1))
control(rankzero(0,1,bind(7,1)),5)
control(rankzero(6,1,bind(0,0,8)),5)
print("heads",p**5,p**4,21*p,"rank-zero fifth-capable",2*p)

