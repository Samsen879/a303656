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
p,F,add,quo,digit,frame,raw,nodes,basev,move,N,W,ey = (
    P[k] for k in ("p","F","add","quo","digit","frame","raw","nodes",
                   "basev","move","N","W","ey"))
assert p==11

C = {}
def interp(coeff,point):
    f = [0]*6
    for a,c in coeff.items():
        k = prod(comb(x,y) for x,y in zip(point,a))
        if k:
            f = [x+k*y for x,y in zip(f,c)]
    return tuple(x%p**8 for x in f)

for X,s,*v in sorted(nodes((1,1,2,2,2,2,2),7),key=sum):
    f,_ = raw(X,s,v,8)
    C[X,s,*v] = tuple((x-y)%p**8 for x,y in zip(f,interp(C,(X,s,*v))))
assert len(C)==396
assert all(tuple(x%p**7 for x in c)==P["C"].get(a,(0,)*6)
           for a,c in C.items())
assert all(c[2]%p**5==0 and c[3]%p**6==0 and c[4]%p**7==0 and c[5]==0
           for c in C.values())

@lru_cache(None)
def local(X,s):
    D = {}
    for (i,j,*a),c in C.items():
        k = comb(X,i)*comb(s,j)
        a = tuple(a)
        D[a] = tuple((x+k*y)%p**8 for x,y in zip(D.get(a,(0,)*6),c))
    return D

def val(X,s,v):
    return interp(local(X,s),v)

def step(a,b):
    return -a*pow(b,-1,p)%p

T = add(N,W,6)
R = add(add((2,7,1,0,0),W,6),T,10)
E,O = (7,4,0,1,0),(0,)*5

def v0(X,s,q,r,j):
    return move(basev(X,s),q+10*r,r,j)

def div(X,s,v,i,k):
    return quo(val(X,s,v)[i:i+1],p**k)[0]

def qinfo(X,s):
    a = 5*(X+1)%p
    c = div(X,s,v0(X,s,0,0,0),2,5)%p
    b = (div(X,s,v0(X,s,1,0,0),2,5)-c-a)%p
    (q,d), = [(q,(2*a*q+b)%p) for q in range(p)
              if not (a*q*q+b*q+c)%p
              and (X!=8 or (2*a*q+b)%p==6)]
    return q,d

def sec(X,s,v,i):
    v = add(v,ey,p**i*step(div(X,s,v,0,i+3),3*X))
    return add(v,W,p**i*step(div(X,s,v,1,i+4),X*X))

def start(X,s,q,d,r,j):
    v = sec(X,s,v0(X,s,q,r,j),1)
    if d:
        v = add(v,T,p*step(div(X,s,v,2,6),d))
    return v

def wmove(v,k,l,m):
    return add(add(add(v,T,p*k),R,p*l),E,p*m)

def tail(X,s,v):
    return quo(val(X,s,v)[2:],p**7)

def control(X,s,q,d,r,j,k,live,row=0):
    v = sec(X,s,wmove(start(X,s,q,d,r,j),k,0,0),2)
    f = tail(X,s,v)
    if live:
        assert not any(f[1:])
        if d:
            v = add(v,T,p**2*step(f[0],d))
        assert not any(tail(X,s,v))
        v = sec(X,s,v,3)
        v = add(v,ey,p**4*step(div(X,s,v,0,7),3*X))
    else:
        assert f[row-28]
        v = add(v,ey,p**3*step(div(X,s,v,0,6),3*X))
    level = 8 if live else 7
    ft,x = raw(X,s,v,level)
    assert not any(ft) and not any(F(x,p**level))
    assert tuple(a%p**2 for a in x)==raw(X,s,O,2)[1]
    if not live:
        cols,c = digit(x,7)
        assert c[row]==f[row-28]
        assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print("original",X,s,q,r,j,k,level,x)

counts = []
for s in range(p):
    for X in (3,8,10):
        q,d = qinfo(X,s)

        def normal(r,j):
            v = v0(X,s,q,r,j)
            return (div(X,s,add(v,ey,1),1,4)-div(X,s,v,1,4))%p

        assert all(normal(r,j)==normal(0,0) for r,j in nodes((1,1),1))

        if X==10:
            for r,j in nodes((1,1),3):
                assert val(X,s,v0(X,s,q,r,j))[4:]==(8*p**7,0)
            if s==0:
                control(X,s,q,d,0,0,0,False,30)
            continue

        if X==8:
            c = div(X,s,start(X,s,q,d,0,0),3,7)%p
            for r,j in nodes((1,1),5):
                assert val(X,s,start(X,s,q,d,r,j))[3:] == (
                    p**7*((c-4*r)%p),0,0)
            if s==0:
                control(X,s,q,d,c*pow(4,-1,p)%p,0,0,True)
                control(X,s,q,d,0,0,0,False,29)
            continue

        @lru_cache(None)
        def T8(r,j,k,l=0,m=0):
            v = wmove(start(X,s,q,d,r,j),k,l,m)
            return tail(X,s,sec(X,s,v,2))

        @lru_cache(None)
        def bc(r,j):
            c = T8(r,j,0)[0]
            return (T8(r,j,1)[0]-c-9)%p,c

        for r,j,k,l,m in nodes((1,)*5,5):
            b,c = bc(r,j)
            assert T8(r,j,k,l,m)==((9*k*k+b*k+c)%p,0,0,0)

        def delta(r,j):
            b,c = bc(r,j)
            return (b*b-36*c)%p

        c = delta(0,0)
        b = (delta(1,0)-c-4)%p
        for r,j in nodes((1,1),8):
            assert delta(r,j)==(4*r*r+b*r+c)%p
        counts.append(sum(y*y%p==(4*r*r+b*r+c)%p
                          for r in range(p) for y in range(p)))
        print("double discriminant",s,b,c,counts[-1])
        if s==0:
            r = next(r for r in range(p)
                     if any(y*y%p==(4*r*r+b*r+c)%p for y in range(p)))
            e,f = bc(r,0)
            k = next(k for k in range(p) if not (9*k*k+e*k+f)%p)
            control(X,s,q,d,r,0,k,True)
            control(X,s,q,d,0,0,0,False,28)

assert counts==[10,21,10,10,10,10,21,10,10,10,10]
print("jet",len(C),"heads",22,"N8",(sum(counts)+1)*p**18)

