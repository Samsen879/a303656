from contextlib import redirect_stdout
from io import StringIO
from math import comb,prod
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

p,F,add,digit,frame,raw,nodes,W,T,O,start,qinfo,step,div,v8,H,v0,V = (
    P[k] for k in ("p","F","add","digit","frame","raw","nodes","W","T","O",
                   "start","qinfo","step","div","v8","H","v0","V"))
tail9 = P.get("v9") or P["tail"]
heads9 = P.get("heads") or P["hd"]

X,s = 8,9
q,d = qinfo(X,s)
r = div(X,s,start(X,s,q,d,0,0),3,7)*pow(4,-1,p)%p
assert (p,q,d,r)==(11,2,6,8)

C = {}
def row31(v):
    return sum(prod(comb(x,y) for x,y in zip(v,a))*c
               for a,c in C.items()) % p**10

for v in sorted(nodes((1,)*5,4),key=sum):
    f,_ = raw(X,s,v,10)
    C[v] = (f[5]-row31(v)) % p**10
    assert f[5]%p**9==V(X,s,v)[5]
assert len(C)==126 and all(c%p**8==0 for c in C.values())

L = (3,-4,-5,-5,1)
R = add(add((2,7,1,0,0),W,6),T,10)
E = (7,4,0,1,0)
assert all(sum(x*y for x,y in zip(L,u))%p==0 for u in (R,E))

for j in range(5):
    v = v0(X,s,q,r,j)
    assert row31(v)==p**9*((5+4*j)%p)
    if j==4:
        continue
    for i in range(5):
        e = tuple(int(k==i) for k in range(5))
        assert row31(add(v,e,p))==p**9*((5+4*j+L[i])%p)

for j in range(p):
    assert row31(start(X,s,q,d,r,j))==10*p**9

for j in (0,1):
    v = v8(X,s,q,d,r,j,0,0,0)
    l = tail9(X,s,v)[1]*pow(4,-1,p)%p
    v = v8(X,s,q,d,r,j,0,l,0)
    a,*rest = tail9(X,s,v)
    assert not any(rest)
    v = add(v,T,p**3*step(a,d))
    v = H(X,s,heads9(X,s,v,4),5)
    f,x = raw(X,s,v,9)
    assert not any(f) and not any(F(x,p**9))
    assert tuple(a%p**2 for a in x)==raw(X,s,O,2)[1]
    assert row31(v)==10*p**9
    cols,c = digit(x,9)
    assert c[31]==10
    assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print("ninth root j",j,"row31 carry",c[31],"original",x)

print("weighted graph nodes",len(C),"X8 s9 N10",0)

