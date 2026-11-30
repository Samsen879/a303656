from contextlib import redirect_stdout
from io import StringIO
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

p,F,add,quo,digit,frame,nodes,unit,bind,original,step,jet,lower,critical,linear,gate,K = (
    P[k] for k in ("p","F","add","quo","digit","frame","nodes","unit","bind",
                   "original","step","jet","lower","critical","linear","gate","K"))
assert p==11
V,C = jet(0,8)
assert len(C)==168
assert all(tuple(x%p**7 for x in c)==P["C0"].get(a,(0,)*6)
           for a,c in C.items())

def raw(b,s,t,v):
    return V(b,add(lower(b,s,t),v,p))

def carry(b,s,t,v):
    return quo(raw(b,s,t,v),p**7)

def theta(b,t):
    return (t-critical(b))%p

for b,s,t,*v in nodes((1,2,2,3,3,3,3,3),7):
    assert raw(b,s,t,v)[2:] == (p**7*(2*theta(b,t)**3%p),0,0,0)

def n0(b,s):
    return step(linear(b,s,critical(b))[-1],16)

def singular(b,s,x,r,j,w):
    return bind(x,9*n0(b,s)+2*x,r,j,w)

def centers(b,s):
    t = critical(b)
    _,_,_,M,_ = linear(b,s,t)
    xc = step(M+180*n0(b,s),3)
    def B(r):
        return carry(b,s,t,singular(b,s,xc,r,0,0))[1]
    rc = step(B(1)-B(0)-4,8)
    return xc,rc

for b,s,x,r,j,w in nodes((1,2,3,3,3,3),9):
    xc,rc = centers(b,s)
    Z = r+7*w
    f = carry(b,s,critical(b),singular(b,s,xc+x,rc+r,j,w))
    assert f[1:] == (4*Z*(Z+2*x)%p,0,0,0,0)

for b,s,j,w in nodes((1,2,3,3),9):
    xc,rc = centers(b,s)
    v = singular(b,s,xc,rc+4*w,j,w)
    assert not any(carry(b,s,critical(b),v))

def physical(b,s,t,v,L,row=0,want=0):
    u = add(lower(b,s,t),v,p)
    f,x = original(0,b,u,L)
    assert not any(f) and not any(F(x,p**L))
    assert tuple(y%p**2 for y in x)==original(0,b,(0,)*5,2)[1]
    if row:
        cols,c = digit(x,L)
        assert c[row]==want
        assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print("physical",b,s,t%p,L,row,want,x)

b,s,t = 1,0,0
th,J = theta(b,t),linear(b,s,t)[-1]
for sign in (-1,1):
    n = (-J+sign*4*th)*pow(16,-1,p)%p
    v = bind(0,9*n)
    v = add(v,K,step(gate(b,s,t,v)[0],4*th))
    physical(b,s,t,v,7,28,7)

t = critical(b)
xc,rc = centers(b,s)
physical(b,s,t,singular(b,s,xc,rc+1,0,0),7,15,4)
physical(b,s,t,singular(b,s,xc,rc,0,0),8)

v = singular(b,s,xc+1,rc,0,0)
H = carry(b,s,t,v)[0]
physical(b,s,t,add(v,unit(5,1),p*step(H,3)),8)
print("nodes",len(C),"N8 per head",31*p**22)

