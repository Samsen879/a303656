from contextlib import redirect_stdout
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

p,F,add,quo,digit,frame,raw,nodes,unit,bind,rankzero = (
    P[k] for k in ("p","F","add","quo","digit","frame","raw","nodes",
                   "unit","bind","rankzero"))
assert p == 11
z = (0,)*5
K = bind(0,0,1)

def original(a,b,u,L):
    return raw(rankzero(a,b,u),L)

def step(x,a):
    return -x*pow(a,-1,p)%p

def jet(a,L):
    M,C = p**L,{}
    def val(b,u):
        out = [0]*6
        for e,c in C.items():
            k = prod(comb(x,y) for x,y in zip((b,*u),e))
            if k:
                out = [x+k*y for x,y in zip(out,c)]
        return tuple(x%M for x in out)
    for b,*u in sorted(nodes((1,2,2,2,2,2),L-1),key=sum):
        f,_ = original(a,b,u,L)
        C[b,*u] = tuple((x-y)%M for x,y in zip(f,val(b,u)))
    return val,C

V0,C0 = jet(0,7)
V6,C6 = jet(6,6)
assert (len(C0),len(C6))==(112,56)
assert all(all(x%p**4==0 for x in c[:2]) and
           all(x%p**6==0 for x in c[2:]) for c in C0.values())
assert all(all(x%p**4==0 for x in c[:2]) and
           all(x%p**5==0 for x in c[2:]) for c in C6.values())

def shift(b):
    return 1+8*b+10*b*b

def sec0(b,X,r,s,t):
    return bind(9+6*b+3*b*b+X,9+3*b*b+2*X,r,s,t)

def lower(b,s,t):
    return sec0(b,0,shift(b)+4*t,s,t)

for b,X,r,s,t in nodes((1,2,2,2,2),5):
    Z = r+7*t-shift(b)
    assert V0(b,sec0(b,X,r,s,t))[1]%p**6 == p**5*(Z*(4*Z-3*X)%p)
for b,s,t in nodes((1,2,2),5):
    assert not any(x%p**6 for x in V0(b,lower(b,s,t)))
for b,X,r,s,t in nodes((1,2,2,2,2),6):
    Z = r+7*t-shift(b)
    assert V0(b,sec0(b,X,r,s,t))[3:] == (p**6*((X+Z)**3%p),0,0)

def sec6(b,X,s,t):
    u = bind(X,2*X+5+9*b+8*b*b,0,s,t)
    H = quo(V6(b,u)[:1],p**4)[0]
    return add(u,K,step(H,-5))

for b,X,s,t in nodes((1,2,2,2),9):
    c = quo(V6(b,sec6(b,X,s,t))[1:],p**5)
    assert (c[0]+2*c[1])%p==7 and c[2:]==(0,0,0)

def gate(b,s,t,v):
    return quo(V0(b,add(lower(b,s,t),v,p)),p**6)

def critical(b):
    return 10+3*b+5*b*b

def linear(b,s,t):
    A,C,*_ = gate(b,s,t,z)
    U,J,*_ = gate(b,s,t,bind(1,0))
    V,*_ = gate(b,s,t,bind(0,1))
    return A,C,(U-A-1)%p,(V-A-10)%p,(J-C-8)%p

for b,s,t,x,y,r,k,w in nodes((1,2,2,3,3,3,3,3),6):
    A,C,L,M,J = linear(b,s,t)
    theta,n = t-critical(b),x+5*y
    assert gate(b,s,t,bind(x,y,r,k,w)) == (
        (A+L*x+M*y+x*x+7*x*y+10*y*y+theta*(4*r+6*w))%p,
        (C+J*n+8*n*n)%p,0,0,0,0)

for b,s,t in nodes((1,2,2),6):
    _,C,_,_,J = linear(b,s,t)
    assert (J*J-32*C)%p==5*(t-critical(b))**2%p

for b,s,x in nodes((1,2,3),6):
    t = critical(b)
    *_,J = linear(b,s,t)
    n = step(J,16)
    assert not any(gate(b,s,t,bind(x,9*n+2*x)))

def control(a,b,u,L,bad=None):
    f,x = original(a,b,u,L)
    assert not any(f) and not any(F(x,p**L))
    _,head = original(a,b,z,2)
    assert tuple(v%p**2 for v in x)==head
    if bad is not None:
        cols,c = digit(x,L)
        assert bad(c)
        assert frame(list(zip(*cols)))[1]([-v for v in c]) is None
    print("control",a,b,L,head[-5:],x)

control(6,7,sec6(7,0,0,0),5,lambda c:c[28]==0 and c[15]==7)
b = 1
u = sec0(b,1,shift(b),0,0)
H = quo(V0(b,u)[:1],p**5)[0]
control(0,b,add(u,unit(5,1),p*step(H,3)),6,lambda c:c[29]==1)

for t in (0,critical(b)):
    _,C,_,_,J = linear(b,0,t)
    n = next(n for n in range(p) if not (8*n*n+J*n+C)%p)
    v = bind(0,9*n)
    if (t-critical(b))%p:
        v = add(v,K,step(gate(b,0,t,v)[0],4*(t-critical(b))))
    control(0,b,add(lower(b,0,t),v,p),7)

print("nodes",len(C0),len(C6),"new vetoes at p6",11,"new p7 heads",10)
print("N6,N7 per a0 head",31*p**16,31*p**19)

