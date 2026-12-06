from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from math import comb, prod
from functools import lru_cache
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

p,F,add,quo,digit,frame,nodes,unit,bind,original,step,lower,critical,centers,n0,K = (
    P[k] for k in ("p","F","add","quo","digit","frame","nodes","unit","bind",
                   "original","step","lower","critical","centers","n0","K"))
O = (0,)*5

def nb(x,a):
    return prod(comb(u,v) for u,v in zip(x,a))

def jet(C,x,M):
    out = [0]*6
    for a,c in C.items():
        k = nb(x,a)
        if k:
            out = [u+k*v for u,v in zip(out,c)]
    return tuple(v%M for v in out)

C = {}
for B,*u in sorted(nodes((1,2,2,2,2,2),8),key=sum):
    f,_ = original(0,B+1,u,9)
    C[B,*u] = tuple((x-y)%p**9 for x,y in zip(f,jet(C,(B,*u),p**9)))
    assert tuple(x%p**8 for x in f)==P["V"](B+1,u)
assert len(C)==294

@lru_cache(None)
def local(B):
    D = {}
    for (i,*a),c in C.items():
        k,a = comb(B,i),tuple(a)
        D[a] = tuple((x+k*y)%p**9 for x,y in zip(D.get(a,(0,)*6),c))
    return D

def packet(B,s,v):
    b = B+1
    return jet(local(B),add(lower(b,s,critical(b)),v,p),p**9)

for B,s,*v in nodes((1,2,3,3,3,3,3),8):
    assert packet(B,s,v)[2:]==(0,0,0,0)

def lift(d,f):
    D = {}
    def evaluate(B,s):
        return sum(nb((B,s),a)*c for a,c in D.items())
    for B,s in sorted(nodes((1,2),d),key=sum):
        D[B,s] = (f(B+1,s)-evaluate(B,s))%p
    return evaluate

N = lift(3,n0)
Xc = lift(3,lambda b,s:centers(b,s)[0])
Rc = lift(4,lambda b,s:centers(b,s)[1])

def sec(B,s,x,r,j,w):
    x += Xc(B,s)
    return bind(x,9*N(B,s)+2*x,Rc(B,s)+r,j,w)

def head9(B,s,j,w,u):
    return quo(packet(B,s,add(sec(B,s,0,4*w,j,w),u,p)),p**8)

@lru_cache(None)
def affine(B,s,j,w):
    C0,D,*_ = head9(B,s,j,w,O)
    U,J,*_ = head9(B,s,j,w,bind(1,0))
    V,*_ = head9(B,s,j,w,bind(0,1))
    R,*_ = head9(B,s,j,w,K)
    return C0,D,(U-C0-1)%p,(V-C0-10)%p,(J-D-8)%p,(R-C0)%p

for B,s,j,w,x,y,r,e,t in nodes((1,2,3,3,4,4,4,4,4),10):
    C0,D,L,M,J,rho = affine(B,s,j,w)
    n = x+5*y
    assert head9(B,s,j,w,bind(x,y,r,e,t))==(
        (C0+L*x+M*y+x*x+7*x*y+10*y*y+rho*(r+7*t))%p,
        (D+J*n+8*n*n)%p,0,0,0,0)

for B,s,j,w in nodes((1,2,3,3),5):
    assert affine(B,s,j,w)[-1]==(affine(B,s,0,0)[-1]+4*w)%p

for B,s,j,w in nodes((1,2,3,3),10):
    _,D,_,_,J,rho = affine(B,s,j,w)
    assert (J*J-32*D-rho*rho)%p==7

def physical(B,s,v,L,bad=0):
    b = B+1
    f,x = original(0,b,add(lower(b,s,critical(b)),v,p),L)
    assert not any(f) and not any(F(x,p**L))
    assert tuple(y%p**2 for y in x)==original(0,b,O,2)[1]
    if bad:
        cols,c = digit(x,L)
        assert c[15]==bad
        assert frame(list(zip(*cols)))[1]([-z for z in c]) is None
    print("original",L,bad,x)

E = unit(5,1)
for Z in (0,9):
    v = sec(0,0,1,Z,0,0)
    v = add(v,E,p*step(quo(packet(0,0,v)[:1],p**7)[0],3))
    c = quo(packet(0,0,v)[1:2],p**8)[0]
    v = add(v,K,p*step(c,8*(Z+1)))
    if Z==0:
        physical(0,0,add(v,K,p),8,8)
    v = add(v,E,p**2*step(quo(packet(0,0,v)[:1],p**8)[0],3))
    physical(0,0,v,9)

rho0 = affine(0,0,0,0)[-1]
w = step(rho0,4)
physical(0,0,sec(0,0,0,4*w,0,w),8,2)
w = (2-rho0)*pow(4,-1,p)%p
_,D,_,_,J,rho = affine(0,0,0,w)
assert rho==2 and (J*J-32*D)%p==0
u = bind(0,9*step(J,16))
u = add(u,K,step(head9(0,0,0,w,u)[0],rho))
physical(0,0,add(sec(0,0,0,4*w,0,w),u,p),9)

counts = [sum((n*n-r*r-7)%p==0 for n in range(p)) for r in range(p)]
assert counts==[0,0,1,2,2,0,0,2,2,1,0]
print("counts",counts,30*p**25,300*p**25)

