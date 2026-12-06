from contextlib import redirect_stdout
from functools import lru_cache
from io import StringIO
from math import comb, prod
from pathlib import Path
import sys

prev, *args = sys.argv[1:]
P = {"__name__": "__main__", "__file__": prev}
saved = sys.argv
try:
    sys.argv = [prev, *args]
    with redirect_stdout(StringIO()):
        exec(compile(Path(prev).read_bytes(), prev, "exec"), P)
finally:
    sys.argv = saved

p,F,add,quo,digit,frame,raw,nodes,ey,W,T,R,E,O,step,nth,fix8,H,heads,tail9,V,Z = (
    P[k] for k in ("p","F","add","quo","digit","frame","raw","nodes","ey","W",
                   "T","R","E","O","step","nth","fix8","H","heads","tail9","V","Z"))
assert p == 11
C = {}

def interp(D,x):
    f = [0]*6
    for a,c in D.items():
        k = prod(comb(u,v) for u,v in zip(x,a))
        if k:
            f = [u+k*v for u,v in zip(f,c)]
    return tuple(u%p**10 for u in f)

for s,*v in sorted(nodes((1,2,2,2,2,2),9),key=sum):
    f,_ = raw(3,s,v,10)
    C[s,*v] = tuple((a-b)%p**10 for a,b in zip(f,interp(C,(s,*v))))
    assert tuple(a%p**9 for a in f)==V(s,tuple(v))
assert len(C)==420
assert all(c[2]%p**5==c[3]%p**6==c[5]%p**8==0 for c in C.values())

@lru_cache(None)
def local(s):
    D = {}
    for (i,*a),c in C.items():
        k,a = comb(s,i),tuple(a)
        D[a] = tuple((x+k*y)%p**10 for x,y in zip(D.get(a,(0,)*6),c))
    return D

@lru_cache(None)
def val(s,v):
    return interp(local(s),v)

def carry(s,v):
    return quo(val(s,v)[2:],p**9)

def normal(s,v,i):
    return add(v,ey,p**i*step(quo(val(s,v)[:1],p**(i+3))[0],9))

def heads10(s,v,i):
    v = normal(s,v,i)
    return add(v,W,p**i*step(quo(val(s,v)[1:2],p**(i+4))[0],9))

def fix9(s,v):
    return normal(s,heads10(s,v,4),5)

@lru_cache(None)
def ninth(s,r,y,j,l=0,m=0,k=0,u=0,w=0):
    if not y:
        c,a,b = Z[s,r]
        l = step(c+a*j,b)
    v = nth(s,r,j,y,l,m)
    v = fix8(s,add(add(add(v,T,p**2*k),R,p**2*u),E,p**2*w))
    a,*rest = tail9(s,v)
    assert not any(rest)
    if y:
        v = fix8(s,add(v,T,p**2*step(a,y)))
    assert not any(tail9(s,v))
    return H(s,heads(s,v,4),5)

def control(s,r,y,v,L=10,row=0):
    f,x = raw(3,s,v,L)
    assert not any(f) and not any(F(x,p**L))
    assert tuple(a%p**2 for a in x)==raw(3,s,O,2)[1]
    if row:
        cols,c = digit(x,L)
        assert c[row]
        assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
        print("blocked",s,r,y,row,c[row],x)
    else:
        print("root",s,r,y,v,x)

simple = {(0,6,2):-4,(5,4,1):-1,(6,0,4):-2,(6,8,2):0}
zero = {(0,2,0):(1,2,5),(7,10,0):(2,2,5),(9,7,0):(-3,-4,1)}

for (s,r,y),slope in simple.items():
    for j in range(p):
        def f(l,m,u=0,w=0):
            return carry(s,ninth(s,r,y,j,l,m,0,u,w))
        c = f(0,0)[1]
        for l,m in nodes((1,1),4):
            assert f(l,m)[1:]==((c+slope*l)%p,0,0)
        for l,m in nodes((1,1),1):
            for u,w in ((1,0),(0,1)):
                assert f(l,m,u,w)[1:]==((c+slope*l)%p,0,0)
        if slope==0:
            assert c==(1+4*j)%p
    j = 0 if slope else step(1,4)
    c = carry(s,ninth(s,r,y,j))[1]
    l = step(c,slope) if slope else 0
    v = ninth(s,r,y,j,l)
    a,*rest = carry(s,v)
    assert not any(rest)
    if (s,r,y)==(6,8,2):
        control(s,r,y,ninth(s,r,y,0),9,29)
    v = fix9(s,add(v,T,p**3*step(a,y)))
    assert not any(carry(s,v))
    control(s,r,y,normal(s,heads10(s,v,5),6))

for (s,r,y),(e,b,a) in zero.items():
    for j in range(p):
        def f(m,k=0,u=0,w=0):
            return carry(s,ninth(s,r,y,j,0,m,k,u,w))
        c = f(0)[1]
        for m in range(4):
            assert f(m)[1:]==((c+e*m)%p,0,0)
        for m in range(2):
            for k,u,w in ((1,0,0),(0,1,0),(0,0,1)):
                assert f(m,k,u,w)[1:]==((c+e*m+b*k)%p,0,0)
        for m in range(3):
            k = step(c+e*m,b)
            assert (f(m,k,1)[0]-f(m,k)[0])%p==a
    if (s,r,y)==(0,2,0):
        control(s,r,y,ninth(s,r,y,0),9,29)
    k = step(carry(s,ninth(s,r,y,0))[1],b)
    v = ninth(s,r,y,0,0,0,k)
    u = step(carry(s,v)[0],a)
    v = ninth(s,r,y,0,0,0,k,u)
    assert not any(carry(s,v))
    control(s,r,y,normal(s,heads10(s,v,5),6))

print("N10",7*p**21)

