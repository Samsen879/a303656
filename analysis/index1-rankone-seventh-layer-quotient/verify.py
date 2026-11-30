from contextlib import redirect_stdout
from io import StringIO
from math import comb,prod
from pathlib import Path
import sys

prev,seedfile,frozen = sys.argv[1:]
P = {"__name__":"__main__","__file__":prev}
saved = sys.argv
try:
    sys.argv = [prev,seedfile,frozen]
    with redirect_stdout(StringIO()):
        exec(compile(Path(prev).read_bytes(),prev,"exec"),P)
finally:
    sys.argv = saved

p,F,add,quo,digit,frame,raw,nodes,basev,move,N,W,ey = (
    P[k] for k in ("p","F","add","quo","digit","frame","raw","nodes",
                   "basev","move","N","W","ey"))
assert p==11

C = {}

def val(X,s,v):
    f = [0]*6
    for a,c in C.items():
        k = prod(comb(x,y) for x,y in zip((X,s,*v),a))
        if k:
            f = [x+k*y for x,y in zip(f,c)]
    return tuple(x%p**7 for x in f)

for X,s,*v in sorted(nodes((1,1,2,2,2,2,2),6),key=sum):
    f,_ = raw(X,s,v,7)
    C[X,s,*v] = tuple((x-y)%p**7 for x,y in zip(f,val(X,s,v)))
assert len(C)==228
assert all(tuple(x%p**6 for x in c)==P["C"].get(a,(0,)*6)
           for a,c in C.items())
assert all(not any(c[4:]) and c[3]%p**6==0 and c[2]%p**5==0
           for c in C.values())

def step(a,b):
    return -a*pow(b,-1,p)%p

T = add(N,W,6)

def v0(X,s,q,r,j):
    return move(basev(X,s),q+10*r,r,j)

def tail(X,s,v):
    return quo(val(X,s,v)[2:],p**6)

def section(X,s,v):
    H = quo(val(X,s,v)[:1],p**4)[0]
    v = add(v,ey,p*step(H,3*X))
    B = quo(val(X,s,v)[1:2],p**5)[0]
    return add(v,W,p*step(B,X*X))

def control(X,s,q,d,live):
    v = section(X,s,v0(X,s,q,0,0))
    t = tail(X,s,v)
    if live:
        assert not any(t[1:])
        if d:
            v = add(v,T,p*step(t[0],d))
        assert not any(tail(X,s,v))
    else:
        assert t[1]

    H = quo(val(X,s,v)[:1],p**5)[0]
    v = add(v,ey,p**2*step(H,3*X))
    if live:
        B = quo(val(X,s,v)[1:2],p**6)[0]
        v = add(v,W,p**2*step(B,X*X))
        H = quo(val(X,s,v)[:1],p**6)[0]
        v = add(v,ey,p**3*step(H,3*X))

    level = 7 if live else 6
    f,x = raw(X,s,v,level)
    assert not any(f) and not any(F(x,p**level))
    _,head = raw(X,s,(0,)*5,2)
    assert tuple(y%p**2 for y in x)==head
    if not live:
        cols,c = digit(x,6)
        assert c[29]==t[1]
        assert frame(list(zip(*cols)))[1]([-y for y in c]) is None
    print("control",X,s,q,d,level,"tail 29",t[1],"original",x)

expected = {3:1,4:0,5:0,8:1,10:1}
heads = total = 0
for X in expected:
    for s in range(p):
        a = 5*(X+1)%p
        c = val(X,s,v0(X,s,0,0,0))[2]//p**5%p
        b = (val(X,s,v0(X,s,1,0,0))[2]//p**5-c-a)%p
        count = 0
        for q in range(p):
            if (a*q*q+b*q+c)%p:
                continue
            d = (2*a*q+b)%p
            want = {3:0,4:5,5:5*d+4,8:d-6,10:0}[X]%p
            for r,j in nodes((1,1),3):
                assert tail(X,s,v0(X,s,q,r,j))[1:]==(want,0,0)
            if want:
                if (X,s)==(8,0):
                    control(X,s,q,d,False)
                continue
            count += 1
            if X==3:
                assert d==0
                for r,j in nodes((1,1),4):
                    assert not any(tail(X,s,section(X,s,v0(X,s,q,r,j))))
            else:
                assert d
            if s==0:
                control(X,s,q,d,True)
            total += p**(16+int(d==0))
        assert count==expected[X]
        heads += bool(count)

assert heads==33 and total==p**18+2*p**17
print("jet",len(C),"heads",heads,"seventh roots",total)

