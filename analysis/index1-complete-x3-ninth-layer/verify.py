from contextlib import redirect_stdout
from functools import lru_cache
from io import StringIO
from math import comb, prod
from pathlib import Path
import sys

prev,*args = sys.argv[1:]
P = {"__name__":"__main__", "__file__":prev}
saved = sys.argv
try:
    sys.argv = [prev,*args]
    with redirect_stdout(StringIO()):
        exec(compile(Path(prev).read_bytes(),prev,"exec"),P)
finally:
    sys.argv = saved

p,F,add,quo,digit,frame,raw,nodes,v0,ey,W,T,R,E,O,sec,start,wmove,qinfo,step,val = (
    P[k] for k in ("p","F","add","quo","digit","frame","raw","nodes","v0",
                   "ey","W","T","R","E","O","sec","start","wmove","qinfo",
                   "step","val"))
gate = P.get("tail") or P["gate"]
X,inv18 = 3,pow(18,-1,p)
assert p==11

C = {}
def interp(D,x):
    f = [0]*6
    for a,c in D.items():
        k = prod(comb(u,w) for u,w in zip(x,a))
        if k:
            f = [x+k*y for x,y in zip(f,c)]
    return tuple(y%p**9 for y in f)

for s,*v in sorted(nodes((1,2,2,2,2,2),8),key=sum):
    f,_ = raw(X,s,v,9)
    C[s,*v] = tuple((a-b)%p**9 for a,b in zip(f,interp(C,(s,*v))))
    assert tuple(y%p**8 for y in f)==val(X,s,v)
assert len(C)==294
assert all(c[2]%p**5==0 and c[3]%p**6==0 and
           c[4]%p**7==0 and c[5]%p**8==0 for c in C.values())

@lru_cache(None)
def coeff(s):
    D = {}
    for (j,*a),c in C.items():
        k,a = comb(s,j),tuple(a)
        D[a] = tuple((x+k*y)%p**9 for x,y in zip(D.get(a,(0,)*6),c))
    return D

@lru_cache(None)
def V(s,v):
    return interp(coeff(s),v)

def div9(s,v,i,e):
    return quo(V(s,v)[i:i+1],p**e)[0]

def tail9(s,v):
    return quo(V(s,v)[2:],p**8)

def H(s,v,i):
    return add(v,ey,p**i*step(div9(s,v,0,i+3),3*X))

def heads(s,v,i):
    v = H(s,v,i)
    return add(v,W,p**i*step(div9(s,v,1,i+4),X*X))

def fix8(s,v):
    return H(s,heads(s,v,3),4)

@lru_cache(None)
def initial(s,r,j):
    q,d = qinfo(X,s)
    assert d==0
    return start(X,s,q,d,r,j)

def w2(s,r,j,k,l=0,m=0):
    return sec(X,s,wmove(initial(s,r,j),k,l,m),2)

@lru_cache(None)
def bc(s,r,j):
    c = gate(X,s,w2(s,r,j,0))[0]
    return (gate(X,s,w2(s,r,j,1))[0]-c-9)%p,c

def nth(s,r,j,y,l=0,m=0):
    k = (y-bc(s,r,j)[0])*inv18%p
    return fix8(s,w2(s,r,j,k,l,m))

D = ((2,2),(2,3),(0,8),(7,2),(1,10),(4,9),(5,5),(4,0),(1,3),(7,8),(0,5))
G = ((3,-2,-3),(3,0,1),(0,-3,2),(5,0,5),(-4,-2,5),(-5,2,-2),
     (2,1,3),(-5,-5,-4),(-4,-5,-2),(5,1,-2),(0,2,-3))
Z = {(0,2):(1,1,5),(7,10):(9,-3,5),(9,5):(6,-2,-1),(9,7):(7,2,1)}

def discr(s,r):
    d,e = D[s]
    return (4*r*r+d*r+e)%p

def g(s,r,y):
    a,b,c = G[s]
    return (-r*r+(r+a)*y+b*r+c)%p

def control(s,v,L,row=0,want=0):
    f,x = raw(X,s,v,L)
    assert not any(f) and not any(F(x,p**L))
    assert tuple(a%p**2 for a in x)==raw(X,s,O,2)[1]
    if row:
        cols,c = digit(x,L)
        assert c[row]==want
        assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print("control",s,L,row,want,x)

counts = []
for s in range(p):
    q,d = qinfo(X,s)
    a = bc(s,0,0)[0]
    b = (bc(s,1,0)[0]-a)%p
    c = (bc(s,0,1)[0]-a)%p
    for r,j in nodes((1,1),4):
        assert bc(s,r,j)[0]==(a+b*r+c*j)%p
    for r,j in nodes((1,1),2):
        v = v0(X,s,q,r,j)
        for direction in (T,R,E):
            ys = [div9(s,add(v,direction,i),3,6)%p for i in range(4)]
            assert (-11*ys[0]+18*ys[1]-9*ys[2]+2*ys[3])%p==0
    for r,j in nodes((1,1),8):
        B,C0 = bc(s,r,j)
        assert (B*B-36*C0)%p==discr(s,r)

    t0,tr,tj = ((-v*inv18)%p for v in (a,b,c))
    for r,j,y,l,m in nodes((1,)*5,6):
        k = t0+tr*r+tj*j+inv18*y
        row = quo(V(s,w2(s,r,j,k,l,m))[3:],p**8)
        want = (g(s,r,y)-(2+2*s)*(y*y-discr(s,r)))%p
        assert row==(want,0,0)

    survivors = []
    for r in range(p):
        for y in range(p):
            if (y*y-discr(s,r))%p or g(s,r,y):
                continue
            survivors.append((r,y))
            if y==0:
                u,al,be = Z[s,r]
                for j in range(p):
                    for l,m in nodes((1,1),3):
                        assert tail9(s,nth(s,r,j,y,l,m)) == (
                            (u+al*j+be*l)%p,0,0,0)
                if s==0:
                    control(s,nth(s,r,0,0),8,28,1)
                    v = nth(s,r,0,0,step(u,be),0)
                    assert not any(tail9(s,v))
                    control(s,H(s,heads(s,v,4),5),9)
            elif s==5:
                v = nth(s,r,0,y)
                t = tail9(s,v)
                assert not any(t[1:])
                v = fix8(s,add(v,T,p**2*step(t[0],y)))
                assert not any(tail9(s,v))
                control(s,H(s,heads(s,v,4),5),9)
    print("s",s,survivors)
    counts.append(len(survivors))

assert counts==[2,0,0,0,0,1,3,1,2,2,0]
print("X3 N9",sum(counts)*p**20)

