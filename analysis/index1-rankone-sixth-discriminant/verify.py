from contextlib import redirect_stdout
from io import StringIO
from math import comb, prod
from pathlib import Path
import sys

old_path, frozen = sys.argv[1:]
old = {"__name__": "__main__", "__file__": old_path}
saved = sys.argv
try:
    sys.argv = [old_path, frozen]
    with redirect_stdout(StringIO()):
        exec(compile(Path(old_path).read_bytes(), old_path, "exec"), old)
finally:
    sys.argv = saved

p,F,add,quo,digit,frame = (
    old[k] for k in ("p","F","add","quo","digit","frame"))
assert p==11 and old["h2"]==(114,0,41,33,44)
K,E,W = (2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)
N,ey = (1,2,0,0,0),(0,1,0,0,0)
zero = (0,)*5

def tangent(n,r,j,t):
    return add(add(add(add(zero,N,n),K,r),E,j),W,t)

def raw(X,s,v,level):
    tau = tangent(X,10*X+28,s,7)
    return old["raw"](add(tau,v,p),level)

def nodes(weights,limit):
    if not weights:
        yield ()
        return
    w,*rest = weights
    for j in range(limit//w+1):
        for a in nodes(rest,limit-j*w):
            yield (j,*a)

weights = (1,1,2,2,2,2,2)
C = {}

def val(X,s,v):
    f = [0]*6
    for a,c in C.items():
        k = prod(comb(x,y) for x,y in zip((X,s,*v),a))
        if k:
            f = [x+k*y for x,y in zip(f,c)]
    return tuple(x%p**6 for x in f)

for X,s,*v in sorted(nodes(weights,5),key=sum):
    f,_ = raw(X,s,v,6)
    C[X,s,*v] = tuple((a-b)%p**6 for a,b in zip(f,val(X,s,v)))
assert len(C)==116
assert all(f[0]%p**3==0 and f[1]%p**4==0 and f[2]%p**5==0
           and not any(f[3:]) for f in C.values())

def first(X,s):
    return 6*X*X+3*X*s+4*X+8*s*s+9*s+5

def bump(X,s):
    return add(zero,ey,first(X,s))

def normal(v):
    x,y,r,s,t = v
    return y-2*x-3*r-s+t

for X,s,*v in nodes(weights,3):
    assert val(X,s,v)[0]//p**3%p == 3*X*(normal(v)-first(X,s))%p
for X,s,n,r,j,t in nodes((1,1,2,2,2,2),4):
    v = bump(X,s)
    B = val(X,s,v)[1]//p**4
    B1 = val(X,s,add(v,tangent(n,r,j,t),1))[1]//p**4
    assert (B1-B)%p == X*X*(5*n+5*r+t)%p

def step(a,b):
    return -a*pow(b,-1,p)%p

def basev(X,s):
    v = bump(X,s)
    B = val(X,s,v)[1]//p**4
    return add(v,W,step(B,X*X))

def move(v,n,r,j):
    return add(v,tangent(n,r,j,6*(n+r)),1)

def control(X,s,q,live):
    v = move(basev(X,s),q,0,0)
    f = quo(val(X,s,v),p**4)
    v = add(v,ey,p*step(f[0],3*X))
    f = val(X,s,v)
    assert not any(x%p**5 for x in f)
    if live:
        assert not any(f[2:])
        v = add(v,W,p*step(f[1]//p**5,X*X))
        f = val(X,s,v)
        assert not any(f[1:])
        v = add(v,ey,p**2*step(f[0]//p**5,3*X))
    level = 6 if live else 5
    f,x = raw(X,s,v,level)
    assert not any(f) and not any(F(x,p**level))
    _,head = raw(X,s,zero,2)
    assert tuple(a%p**2 for a in x)==head
    if not live:
        cols,carry = digit(x,5)
        assert carry[28]==1
        assert frame(list(zip(*cols)))[1]([-a for a in carry]) is None
        print("veto carry",carry[28])
    print("control",X,s,q,level,"head",head[-5:],"original",x)

hist = []
for X in range(1,p):
    counts = []
    for s in range(p):
        v = basev(X,s)

        def tail(n,r,j):
            return quo(val(X,s,move(v,n,r,j))[2:],p**5)

        c,f,g = [tail(i,0,0)[0] for i in range(3)]
        a = (g-2*f+c)*pow(2,-1,p)%p
        b = (f-c-a)%p
        assert a==5*(X+1)%p
        for n,r,j in nodes((1,1,1),2):
            q = n+r
            assert tail(n,r,j)==((a*q*q+b*q+c)%p,0,0,0)
        assert (b*b-4*a*c)%p == (
            -(X-3)**2*(X**4-5*X**3-X**2-5*X-3))%p
        if X==10:
            assert b==3
        roots = [q for q in range(p) if (a*q*q+b*q+c)%p==0]
        counts.append(len(roots))
        if s==0 and X in (3,4,10):
            control(X,s,roots[0],True)
        if (X,s)==(1,0):
            control(X,s,0,False)
    assert len(set(counts))==1
    hist.append(counts[0])

assert hist==[0,0,1,2,2,0,0,2,0,1]
print("scalar root counts",hist)
print("heads at layers 5 and 6",110,p*sum(n>0 for n in hist))
print("original root totals",110*p**12,p*sum(hist)*p**14)

