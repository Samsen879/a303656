from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from math import comb
from functools import lru_cache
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

for k in ("p","F","add","quo","digit","frame","nodes","unit","bind",
          "original","step","lower","critical","K","O","jet","local",
          "packet","sec","affine","head9"):
    globals()[k] = P[k]

C10 = {}
for B,*u in sorted(nodes((1,2,2,2,2,2),9),key=sum):
    f,_ = original(0,B+1,u,10)
    C10[B,*u] = tuple((x-y)%p**10 for x,y in zip(f,jet(C10,(B,*u),p**10)))
    assert tuple(x%p**9 for x in f)==jet(local(B),u,p**9)
assert len(C10)==420

@lru_cache(None)
def local10(B):
    D = {}
    for (i,*a),c in C10.items():
        k,a = comb(B,i),tuple(a)
        D[a] = tuple((x+k*y)%p**10 for x,y in zip(D.get(a,(0,)*6),c))
    return D

def pkt(B,s,v):
    b = B+1
    return jet(local10(B),add(lower(b,s,critical(b)),v,p),p**10)

def tail(B,s,v):
    return quo(pkt(B,s,v)[2:],p**9)

V = add(bind(0,0,0,0,1),K,4)

def slope(B,s,j,w,u):
    v = add(sec(B,s,0,4*w,j,w),u,p)
    diff = (pkt(B,s,add(v,V,p))[1]-pkt(B,s,v)[1])%p**10
    return quo((diff,),p**9)[0]

for B in range(10):
    for s,x,r,j,w in nodes((2,3,3,3,3),11):
        f = tail(B,s,sec(B,s,x,r,j,w))
        assert f[1]==(x+r+7*w)**3%p and f[2:]==(0,0)
    for s,j,w in nodes((2,3,3),11):
        assert tail(B,s,sec(B,s,0,4*w,j,w))==(0,0,0,0)

for B,s,j,w,*u in nodes((1,2,3,3,4,4,4,4,4),6):
    J,rho = affine(B,s,j,w)[-2:]
    n = sum(a*b for a,b in zip((1,5,7,6,5),u))
    assert slope(B,s,j,w,u)==(-3*rho+(9+2*B)*(n-step(J,16)))%p

print("group certificate",len(C10))

def physical(v,L,bad=None):
    f,x = original(0,1,add(lower(1,0,critical(1)),v,p),L)
    assert not any(f) and not any(F(x,p**L))
    assert tuple(z%p**2 for z in x)==original(0,1,O,2)[1]
    if bad:
        i,c0 = bad
        cols,c = digit(x,L)
        assert c[i]==c0
        assert frame(list(zip(*cols)))[1]([-z for z in c]) is None
    print("original",L,bad,x)

ey = unit(5,1)
for Z in (0,9):
    v = sec(0,0,1,Z,0,0)
    v = add(v,ey,p*step(quo(packet(0,0,v)[:1],p**7)[0],3))
    v = add(v,K,p*step(quo(packet(0,0,v)[1:2],p**8)[0],8*(Z+1)))
    v = add(v,ey,p**2*step(quo(packet(0,0,v)[:1],p**8)[0],3))
    physical(v,9,(29,(1+Z)**3%p))

for rho in (2,9,3):
    w = (rho-affine(0,0,0,0)[-1])*pow(4,-1,p)%p
    _,D,_,_,J,r = affine(0,0,0,w)
    assert r==rho
    for n in [n for n in range(p) if (D+J*n+8*n*n)%p==0]:
        u = bind(0,9*n)
        u = add(u,K,step(head9(0,0,0,w,u)[0],rho))
        v = add(sec(0,0,0,4*w,0,w),u,p)
        d = (J+16*n)%p
        T = quo(pkt(0,0,v)[1:2],p**9)[0]
        if d:
            v = add(v,bind(1,0),p**2*step(T,d))
        else:
            v = add(v,V,p*step(T,-3*rho))
            if rho==2:
                physical(add(v,V,p),9,(15,-3*rho%p))
        H = quo(pkt(0,0,v)[:1],p**9)[0]
        v = add(v,K,p**2*step(H,rho))
        physical(v,10)

print("N10",10*p**28,100*p**28)

