from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from math import comb
from functools import lru_cache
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

for k in ("p","F","add","quo","digit","frame","nodes","bind","original",
          "step","lower","critical","K","O","jet","sec","affine","head9","pkt"):
    globals()[k] = P[k]
local10 = P.get("local10",P.get("l10"))
V = P.get("V",P.get("Vdir"))

C11 = {}
for B,*u in sorted(nodes((1,2,2,2,2,2),10),key=sum):
    f,_ = original(0,B+1,u,11)
    C11[B,*u] = tuple((x-y)%p**11 for x,y in zip(f,jet(C11,(B,*u),p**11)))
    assert tuple(x%p**10 for x in f)==jet(local10(B),u,p**10)
assert len(C11)==672

@lru_cache(None)
def local11(B):
    D = {}
    for (i,*a),c in C11.items():
        k,a = comb(B,i),tuple(a)
        D[a] = tuple((x+k*y)%p**11 for x,y in zip(D.get(a,(0,)*6),c))
    return D

def packet11(B,s,v):
    b = B+1
    return jet(local11(B),add(lower(b,s,critical(b)),v,p),p**11)

print("C11",len(C11))
for B in range(10):
    for s,j,w,*u in nodes((2,3,3,4,4,4,4,4),15):
        v = add(sec(B,s,0,4*w,j,w),u,p)
        rho = affine(B,s,j,w)[-1]
        assert quo(packet11(B,s,v)[2:],p**10)==(-rho**3%p,0,0,0)
    print("ball",B+1)

# Full original-coordinate witnesses in the b=1, s=j=0 parent.
for rho in (2,9,3,4,7,8):
    w = (rho-affine(0,0,0,0)[-1])*pow(4,-1,p)%p
    _,D,_,_,J,r = affine(0,0,0,w)
    assert r==rho
    roots = [n for n in range(p) if (D+J*n+8*n*n)%p==0]
    assert len(roots)==(1 if rho in (2,9) else 2)
    for n in roots:
        u = bind(0,9*n)
        u = add(u,K,step(head9(0,0,0,w,u)[0],rho))
        v = add(sec(0,0,0,4*w,0,w),u,p)
        d = (J+16*n)%p
        T = quo(pkt(0,0,v)[1:2],p**9)[0]
        if d:
            v = add(v,bind(1,0),p**2*step(T,d))
        else:
            v = add(v,V,p*step(T,-3*rho))
        H = quo(pkt(0,0,v)[:1],p**9)[0]
        v = add(v,K,p**2*step(H,rho))

        f,x = original(0,1,add(lower(1,0,critical(1)),v,p),10)
        full = F(x,p**10)
        assert not any(f) and len(full)==33 and not any(full)
        assert tuple(y%p**2 for y in x)==original(0,1,O,2)[1]
        cols,c = digit(x,10)
        assert c[28]==-rho**3%p
        assert frame(list(zip(*cols)))[1]([-z for z in c]) is None
        print("original",rho,n,c[28],x)

print("N11",[0]*10)

