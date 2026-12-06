from contextlib import redirect_stdout
from io import StringIO
from itertools import product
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

p, F, graph, add, unit, quo, digit, frame = (
    old[k] for k in ("p","F","graph","add","unit","quo","digit","frame"))
h = (3139,6292,1009,1001,2585)
assert p == 11 and old["h"] == h

def samples(n,d):
    return sorted((a for a in product(range(d+1), repeat=n)
                   if sum(a)<=d), key=sum)

mods = (p**5,p**5,p**2,p**2,p**2,p**2)
C = {}

def val(u):
    v = [0]*6
    for a,c in C.items():
        k = prod(comb(x,y) for x,y in zip(u,a))
        v = [x+k*y for x,y in zip(v,c)]
    return tuple(x % m for x,m in zip(v,mods))

def packet(u):
    f,x = graph(add(h,u,p**3),11)
    return quo(f[:2],p**6)+quo(f[2:],p**9),x

for a in samples(5,3):
    f,_ = packet(a)
    C[a] = tuple((x-y) % m for x,y,m in zip(f,val(a),mods))
assert len(C)==56

K,E,W = (2,7,1,0,0),(7,4,0,1,0),(1,1,0,0,1)
ex,zero = unit(5,0),(0,)*5

def bind(u,r,s,t):
    return add(add(add(u,K,r),E,s),W,t)

# Recover the earlier locus and regular veto from the new packet.
for u in samples(5,2):
    x,y,r,s,t = u
    X,Y = x-2*r-7*s-t, y-7*r-4*s-t
    ell = Y-2*X-9
    assert val(u)[0] % p == ell*(7*(Y+1)+3*ell) % p
    assert val(u)[1] % p == 2*ell**2 % p
for X in range(p):
    Y = (2*X+9) % p
    for r,s,t in samples(3,3):
        z = X+r+7*t
        f = val(bind((X,Y,0,0,0),r,s,t))
        assert f[3] % p == z**3 % p
        if r+s+t<=2:
            assert quo(f[:2],p)[1] % p == (4*z*z-(Y+1)**2) % p

head = (6,10,0,0,0)
jetnodes = [a for a in samples(7,3) if sum(a[2:])<=1]
assert len(jetnodes)==40
for r,s,*v in jetnodes:
    u = bind(head,r,s,3*r+7)
    assert val(add(u,v,p))[2:] == (p*(-r**3 % p),0,0,0)

strata = [[],[],[]]
for r in range(p):
    def b9(s,v):
        u = bind(head,r,s,(3*r+7) % p)
        return quo(val(add(u,v,p))[:2],p**2)[1] % p
    def gb(s):
        gamma = b9(s,zero)
        return gamma,(b9(s,ex)-gamma-8) % p
    # The ninth gate has degree at most two in (s,v).
    for s,*v in samples(6,2):
        gamma,beta = gb(s)
        x,y,R,S,T = v
        lam = x+5*y-4*R-27*S-6*T
        assert b9(s,v) == (8*lam**2+beta*lam+gamma) % p
    for s in range(3):
        gamma,beta = gb(s)
        assert (beta**2-32*gamma) % p == (r*r+7) % p
    n = sum(z*z % p == (r*r+7) % p for z in range(p))
    strata[n].append(r)
assert strata == [[0,1,5,6,10],[2,9],[3,4,7,8]]

def control(u,level,carry):
    f,x = packet(u)
    assert not any(F(x,p**level))
    x = tuple(a % p**level for a in x)
    cols,rhs = digit(x,level)
    assert frame(list(zip(*cols)))[1]([-a for a in rhs]) is None
    if level==10:
        assert rhs[28]==carry and f[2:]==(p*carry,0,0,0)
    else:
        assert f[2:]==(0,0,0,0)
    print("blocked at",level+1,"row-28 carry",rhs[28],"coordinates",x)
    return x

simple = control((2800,5503,784,0,5),10,6)
double = control((980,3359,475,0,24),10,3)
rzero = control(bind(head,0,0,7),8,0)
f,parent = graph(h,3)
assert not any(f) and parent[-5:]==(477,968,1009,1001,1254)
assert all(tuple(x % p**3 for x in w)==parent for w in (simple,double,rzero))
print("tail nodes",len(jetnodes),"N11 simple/double",0,0)

