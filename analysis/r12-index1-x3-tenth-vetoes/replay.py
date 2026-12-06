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
p,F,add,quo,digit,frame,raw,nodes,ey,W,T,R,E,O = (
    P[k] for k in ("p","F","add","quo","digit","frame","raw","nodes",
                   "ey","W","T","R","E","O"))
step,nth,fix8,H,heads,tail9,V,discr,g,Z,v0,qinfo = (
    P[k] for k in ("step","nth","fix8","H","heads","tail9","V","discr",
                   "g","Z","v0","qinfo"))
X = 3
assert p==11

C = {}
def interp(coeff,point):
    return sum(prod(comb(x,y) for x,y in zip(point,n))*c
               for n,c in coeff.items()) % p**10

for s,*v in sorted(nodes((1,2,2,2,2,2),9),key=sum):
    f,_ = raw(X,s,v,10)
    C[s,*v] = (f[4]-interp(C,(s,*v))) % p**10
    assert f[4]%p**9==V(s,tuple(v))[4]
assert len(C)==420 and all(c%p**7==0 for c in C.values())

@lru_cache(None)
def local(s):
    D = {}
    for (i,*n),c in C.items():
        n = tuple(n)
        D[n] = (D.get(n,0)+comb(s,i)*c)%p**10
    return D

def row30(s,v):
    return interp(local(s),v)

veto = {(6,2,8):10,(8,0,5):8,(8,5,8):7,(9,5,0):8}
branches = [(s,r,y) for s in range(p) for r in range(p) for y in range(p)
            if (y*y-discr(s,r))%p==0 and g(s,r,y)==0]
assert len(branches)==11 and set(veto)<=set(branches)

for s,r,y in branches:
    t = veto.get((s,r,y),0)
    q,d = qinfo(X,s)
    assert d==0
    for j in range(p):
        v = v0(X,s,q,r,j)
        for direction in (T,R,E):
            a,b,c,e = [row30(s,add(v,direction,i))//p**7%p
                       for i in range(4)]
            # Six times the derivative of the leading cubic at zero.
            assert (-11*a+18*b-9*c+2*e)%p==0
        for l,m in nodes((1,1),2):
            assert row30(s,nth(s,r,j,y,l,m))==t*p**9
    print("row30",s,r,y,t)

def ninth(s,r,y,j=0,l=0,m=0):
    if y==0:
        c,a,b = Z[s,r]
        l = step(c+a*j,b)
    v = nth(s,r,j,y,l,m)
    a,*rest = tail9(s,v)
    assert not any(rest)
    if y:
        v = fix8(s,add(v,T,p**2*step(a,y)))
    assert not any(tail9(s,v))
    return H(s,heads(s,v,4),5)

def packet(s,v):
    return raw(X,s,v,10)[0]

def normal(s,v,i):
    a = quo(packet(s,v)[:1],p**(i+3))[0]
    return add(v,ey,p**i*step(a,3*X))

def heads10(s,v,i):
    v = normal(s,v,i)
    b = quo(packet(s,v)[1:2],p**(i+4))[0]
    return add(v,W,p**i*step(b,X*X))

def fix9(s,v):
    return normal(s,heads10(s,v,4),5)

def check(s,v,L,row=0,want=0):
    f,x = raw(X,s,v,L)
    assert not any(f) and not any(F(x,p**L))
    assert tuple(a%p**2 for a in x)==raw(X,s,O,2)[1]
    if row:
        cols,c = digit(x,L)
        assert c[row]==want
        assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print("original control",s,L,row,want,x)

check(6,ninth(6,2,8),9,30,10)
check(9,ninth(9,5,0),9,30,8)

s,r,y = 0,6,2
v = ninth(s,r,y,0,1,0)
assert quo(packet(s,v)[2:],p**9)==(10,0,0,0)
trial = fix9(s,add(v,T,p**3))
assert quo(packet(s,trial)[2:],p**9)==(1,0,0,0)
v = fix9(s,add(v,T,p**3*step(10,y)))
assert not any(packet(s,v)[2:])
v = normal(s,heads10(s,v,5),6)
check(s,v,10)
print("weighted nodes",len(C),"uniform vetoes",len(veto),"tenth section",v)

