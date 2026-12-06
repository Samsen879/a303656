from hashlib import sha256
from math import comb, prod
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
catalog = json.loads(checked("final_cpp_canonical.json",
    "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"))
p,R,constants = (ns[k] for k in ("p","residual","k"))
seed = tuple(x for row in catalog[1][0] for x in row[1:])
assert p==11 and seed[:3]==(0,0,1)

def F(x,m):
    blocks = [[constants[i],*x[8*i:8*i+8]] for i in range(4)]
    return tuple(R(blocks,m,twist=1))+((x[2]-1)%m,)

def add(a,b,c):
    return tuple(x+c*y for x,y in zip(a,b))

def unit(n,j):
    return tuple(int(i==j) for i in range(n))

def quo(v,q):
    assert all(x%q==0 for x in v)
    return tuple(x//q for x in v)

def frame(A):
    m,n = len(A),len(A[0])
    B = [list(row)+list(unit(m,i)) for i,row in enumerate(A)]
    piv = []
    for j in range(n):
        i = len(piv)
        k = next((k for k in range(i,m) if B[k][j]%p),None)
        if k is None:
            continue
        B[i],B[k] = B[k],B[i]
        a = pow(B[i][j],-1,p)
        B[i] = [a*x%p for x in B[i]]
        for k,row in enumerate(B):
            if k!=i and row[j]%p:
                B[k] = [(x-row[j]*y)%p for x,y in zip(row,B[i])]
        piv.append(j)
    def solve(b):
        c = [sum(x*y for x,y in zip(row[n:],b))%p for row in B]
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
free = [i for i in range(32) if i not in piv]
out = [i for i in range(33) if i not in rows]
assert free==[27,28,29,30,31] and out==[14,15,28,29,30,31]
minor,regular = frame([[J[i][j] for j in piv] for i in rows])
assert len(minor)==27

h2 = (114,0,41,33,44)

def raw(t,L):
    h = add(h2,t,p**2)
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

origin = (0,2,3,8,6)
K,E,W = (2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)

def bind(X,Y,r=0,s=0,t=0):
    return add(add(add(add(origin,(X,Y,0,0,0),1),K,r),E,s),W,t)

def nodes(weights,limit):
    if not weights:
        yield ()
        return
    w,*rest = weights
    for j in range(limit//w+1):
        for q in nodes(rest,limit-j*w):
            yield (j,*q)

C = {}

def val(t):
    f = [0]*6
    for a,c in C.items():
        k = prod(comb(x,y) for x,y in zip(t,a))
        if k:
            f = [x+k*y for x,y in zip(f,c)]
    return tuple(x%p**7 for x in f)

for t in sorted(nodes((2,)*5,6),key=sum):
    f,_ = raw(t,7)
    C[t] = tuple((x-y)%p**7 for x,y in zip(f,val(t)))
assert len(C)==56
assert all(all(x%p**4==0 for x in c[:2]) and
           all(x%p**6==0 for x in c[2:]) for c in C.values())

for X,Y,r,s,t in nodes((2,)*5,4):
    f = val(bind(X,Y,r,s,t))
    L = Y-2*X
    assert tuple(x//p**4%p for x in f[:2]) == (
        L*(3*X+10*L)%p,2*L*L%p)

for X,r,s,t in nodes((2,)*4,5):
    f = val(bind(X,2*X,r,s,t))
    z = X+r+7*t
    H = 6*X+6*r+9*t+6*X*X+7*X*r+3*X*s+5*X*t+8*r*r+6*r*t+2*t*t
    assert tuple(x%p for x in quo(f[:2],p**5)) == (H%p,4*(z*z-X*X)%p)

for X,r,s,t,*v in nodes((2,)*4+(3,)*5,6):
    f = val(add(bind(X,2*X,r,s,t),v,p))
    assert quo(f[3:],p**6) == ((X+r+7*t)**3%p,0,0)
assert add(K,W,3)==(5,10,1,0,3)

def control(t,L,j,a):
    _,x = raw(t,L)
    assert not any(F(x,p**L))
    cols,c = digit(x,L)
    assert c[j]==a
    assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
    print("blocked at",L+1,"row",j,"carry",a,"coordinates",x)
    return x

x = control(add(bind(1,2),unit(5,1),7*p),6,29,1)
y = control(bind(1,2,t=1),5,15,10)
f,parent = raw((0,)*5,2)
assert not any(f)
assert parent == (
    110,66,1,77,35,17,66,33,85,70,78,29,107,57,22,11,
    62,59,49,105,45,102,33,77,26,62,35,114,0,41,33,44)
assert all(tuple(a%p**2 for a in z)==parent for z in (x,y))
print("parents at level 3 / capable of level 5 / capable of level 6",
      p**5,p**4,21*p**2)
print("level-6 rank one / rank zero",20*p**2,p**2)

