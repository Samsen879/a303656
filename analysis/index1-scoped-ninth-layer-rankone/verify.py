from contextlib import redirect_stdout
from functools import lru_cache
from io import StringIO
from math import comb,prod
from pathlib import Path
import sys

prev,*args = sys.argv[1:]
P = {"__name__":"__main__","__file__":prev}
saved = sys.argv
try:
    sys.argv = [prev,*args]
    with redirect_stdout(StringIO()):
        exec(compile(Path(prev).read_bytes(),prev,"exec"),P)
finally:
    sys.argv = saved

p,F,add,quo,digit,frame,raw,nodes,v0,ey,W,T,O,sec,start,wmove,qinfo,step,gate,div = (
    P[k] for k in ("p","F","add","quo","digit","frame","raw","nodes","v0","ey",
                   "W","T","O","sec","start","wmove","qinfo","step","tail","div"))
assert p==11

def low(X,s,q,d,r,j,k,l=0,m=0):
    return sec(X,s,wmove(start(X,s,q,d,r,j),k,l,m),2)

def v8(X,s,q,d,r,j,k,l=0,m=0):
    v = low(X,s,q,d,r,j,k,l,m)
    if d:
        v = add(v,T,p**2*step(gate(X,s,v)[0],d))
    assert not any(gate(X,s,v))
    v = sec(X,s,v,3)
    return add(v,ey,p**4*step(div(X,s,v,0,7),3*X))

C = {}
def interp(D,x):
    f = [0]*6
    for a,c in D.items():
        k = prod(comb(u,w) for u,w in zip(x,a))
        if k:
            f = [a+k*b for a,b in zip(f,c)]
    return tuple(y%p**9 for y in f)

for X,s,*v in sorted(nodes((1,1,2,2,2,2,2),8),key=sum):
    f,_ = raw(X,s,v,9)
    C[X,s,*v] = tuple((a-b)%p**9 for a,b in zip(f,interp(C,(X,s,*v))))
assert len(C)==690
assert all(tuple(x%p**8 for x in c)==P["C"].get(a,(0,)*6)
           for a,c in C.items())
assert all(c[2]%p**5==0 and c[3]%p**6==0 and
           c[4]%p**7==0 and c[5]%p**8==0 for c in C.values())

@lru_cache(None)
def local(X,s):
    D = {}
    for (i,j,*a),c in C.items():
        k = comb(X,i)*comb(s,j)
        a = tuple(a)
        D[a] = tuple((x+k*y)%p**9 for x,y in zip(D.get(a,(0,)*6),c))
    return D

def V(X,s,v):
    return interp(local(X,s),v)

def tail(X,s,v):
    return quo(V(X,s,v)[2:],p**8)

def carry(X,s,v,i,e):
    return quo(V(X,s,v)[i:i+1],p**e)[0]

def H(X,s,v,i):
    return add(v,ey,p**i*step(carry(X,s,v,0,i+3),3*X))

def heads(X,s,v,i):
    v = H(X,s,v,i)
    return add(v,W,p**i*step(carry(X,s,v,1,i+4),X*X))

def fix8(X,s,v):
    return H(X,s,heads(X,s,v,3),4)

def check(X,s,v,L,row=0,want=0):
    f,x = raw(X,s,v,L)
    assert not any(f) and not any(F(x,p**L))
    assert tuple(w%p**2 for w in x)==raw(X,s,O,2)[1]
    if row:
        cols,c = digit(x,L)
        assert c[row]==want
        assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print("control",X,s,L,row,want,x)

for s in range(p):
    X = 8
    q,d = qinfo(X,s)
    assert d==6
    r = div(X,s,start(X,s,q,d,0,0),3,7)*pow(4,-1,p)%p
    for j in range(p):
        def section(l,m):
            return v8(X,s,q,d,r,j,0,l,m)
        t = tail(X,s,section(0,0))
        for l,m in nodes((1,1),1):
            assert tail(X,s,section(l,m))[2:]==((8+4*s)%p,0)
        if s!=9:
            continue
        for l,m in nodes((1,1),2):
            assert tail(X,s,section(l,m))[1:]==((t[1]-4*l)%p,0,0)
        if j==0:
            v = section(t[1]*pow(4,-1,p)%p,0)
            a,*rest = tail(X,s,v)
            assert not any(rest)
            v = add(v,T,p**3*step(a,d))
            assert not any(tail(X,s,v))
            check(X,s,H(X,s,heads(X,s,v,4),5),9)
            check(X,s,section(0,0),8,29,8)

X,s,r = 3,0,6
q,d = qinfo(X,s)
assert d==0
for j in range(p):
    c = gate(X,s,low(X,s,q,d,r,j,0))[0]
    b = (gate(X,s,low(X,s,q,d,r,j,1))[0]-c-9)%p
    assert (b*b-36*c)%p==4
    v = v0(X,s,q,r,j)
    g = [carry(X,s,add(v,T,i),3,6)%p for i in range(4)]
    assert (-11*g[0]+18*g[1]-9*g[2]+2*g[3])%p==0
    for y,want in ((2,0),(9,8)):
        k = (y-b)*pow(18,-1,p)%p
        assert (9*k*k+b*k+c)%p==0
        def section(l,m):
            return v8(X,s,q,d,r,j,k,l,m)
        for l,m in nodes((1,1),2):
            assert tail(X,s,section(l,m))[1:]==(want,0,0)
        if j==0 and y==2:
            v = section(0,0)
            a = tail(X,s,v)[0]
            assert tail(X,s,fix8(X,s,add(v,T,p**2)))[0]==(a+y)%p
            v = fix8(X,s,add(v,T,p**2*step(a,y)))
            assert not any(tail(X,s,v))
            check(X,s,H(X,s,heads(X,s,v,4),5),9)
        if j==0 and y==9:
            check(X,s,section(0,0),8,29,8)

print("jet",len(C),"X8 total",p**18,"X3 checked subfibres",p**20,0)

