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

p,F,graph,add,unit,quo,digit,frame = (
    old[k] for k in ("p","F","graph","add","unit","quo","digit","frame"))
h = (3139,6292,1009,1001,2585)
assert p==11 and old["h"]==h
K,E,W = (2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)
zero,ex = (0,)*5,unit(5,0)

def bind(u,r,s,t):
    return add(add(add(u,K,r),E,s),W,t)

def nodes(weights,N):
    if not weights:
        yield ()
        return
    w,*ws = weights
    for a in range(N//w+1):
        for tail in nodes(ws,N-a*w):
            yield (a,*tail)

outer = (2,3,3,3,3,3)
inner = (2,3,3,4,4,4,4,4)
joint = sorted(nodes(outer,10),key=sum)
assert len(joint)==106
C = {}

def val(b,u):
    out = [0]*6
    for a,c in C.items():
        k = prod(comb(x,y) for x,y in zip((b,*u),a))
        if k:
            out = [x+k*y for x,y in zip(out,c)]
    return tuple(x % p**11 for x in out)

def raw(b,u,level=11):
    return graph(add(add(h,E,p**2*b),u,p**3),level)

for b,*u in joint:
    f,_ = raw(b,u)
    C[(b,*u)] = tuple((x-y) % p**11 for x,y in zip(f,val(b,u)))

for b,*u in nodes(outer,6):
    x,y,r,s,t = u
    X,Y = x-2*r-7*s-t,y-7*r-4*s-t
    ell = Y-2*X-9+b
    f = val(b,u)
    assert f[0] % p**7 == p**6*(ell*(7*(Y+1)+3*ell) % p)
    assert f[1] % p**7 == p**6*(2*ell**2 % p)

assert all(c[3] % p**9 == 0 for c in C.values())
for b,X,r,s,t in nodes((2,3,3,3,3),9):
    Y = 2*X+9+10*b
    z = X+r+7*t+8*b
    f = val(b,bind((X,Y,0,0,0),r,s,t))
    assert f[3] % p**10 == p**9*(z**3 % p)
    if 2*b+3*(X+r+s+t)<=7:
        assert f[1] % p**8 == p**7*((4*z*z-(Y+1)**2) % p)

def singular(b,r,s):
    return bind((6+6*b,10,0,0,0),r,s,3*r+7+9*b)

for b,r,s,*v in nodes(inner,10):
    f = val(b,add(singular(b,r,s),v,p))
    assert f[2:] == (p**10*(-(r+2*b)**3 % p),0,0,0)

def c9(b,u,v):
    return tuple(x % p for x in quo(val(b,add(u,v,p))[:2],p**8))

def bg(b,r,s):
    u = singular(b,r,s)
    gamma = c9(b,u,zero)[1]
    return (c9(b,u,ex)[1]-gamma-8) % p,gamma

for b,r,s,*v in nodes(inner,8):
    beta,gamma = bg(b,r,s)
    x,y,R,S,T = v
    lam = x+5*y-4*R-27*S-6*T
    assert c9(b,singular(b,r,s),v)[1] == (8*lam**2+beta*lam+gamma) % p
    if not any(v):
        assert (beta*beta-32*gamma) % p == ((r+2*b)**2+7) % p

def witness(b,r,s,lam,l,rank):
    u = singular(b,r,s)
    v = add((lam,0,0,0,0),W,l)
    H,B = c9(b,u,v)
    H1,B1 = c9(b,u,add(v,K,1))
    assert B==B1==0 and H1!=H
    v = add(v,K,-H*pow((H1-H)%p,-1,p) % p)
    mid = add(u,v,p)

    def high(w):
        return quo(val(b,w)[:2],p**9)

    c = high(mid)
    cols = [tuple((y-x)%p for x,y in zip(c,high(add(mid,k,p**2))))
            for k in (K,ex)]
    piv,solve = frame(list(zip(*cols)))
    assert len(piv)==rank
    z = solve([-x for x in c])
    assert z is not None
    u = add(add(mid,K,p**2*z[0]),ex,p**2*z[1])
    f,x = raw(b,u)
    assert not any(F(x,p**10))
    assert f[2:] == (p**10*(-(r+2*b)**3 % p),0,0,0)
    x = tuple(y%p**10 for y in x)
    cols,rhs = digit(x,10)
    assert frame(list(zip(*cols)))[1]([-a for a in rhs]) is None
    _,parent = raw(b,zero,3)
    assert tuple(y%p**3 for y in x)==parent
    return parent,u,x

parents = []
for b in range(p):
    r = (3-2*b)%p
    beta,gamma = bg(b,r,0)
    lam = next(z for z in range(p) if (8*z*z+beta*z+gamma)%p==0)
    assert (16*lam+beta)%p
    parent,u,x = witness(b,r,0,lam,0,2)
    parents.append(parent)
    if b==1:
        print("b=1 simple",u,x)
assert len(set(parents))==11

beta,gamma = bg(1,0,0)
assert (8*8**2+beta*8+gamma)%p==0 and (16*8+beta)%p==0
_,u,x = witness(1,0,0,8,7,1)
print("b=1 double",u,x)
print("joint graph nodes",len(joint),"first failure at level 11",len(parents))

