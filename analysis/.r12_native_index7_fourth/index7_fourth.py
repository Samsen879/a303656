from hashlib import sha256
from pathlib import Path
import json
import sys
import replay as r

p = 11
path = Path(sys.argv[1])
for name, digest in r.INPUT_HASHES.items():
    assert sha256((path/name).read_bytes()).hexdigest() == digest
sys.path.insert(0,str(path))
from ramified import residual, k

assert tuple(k) == (1740,1722,1688,1362)
cat = json.loads((path/"final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in cat[7][0] for t in row[1:])
assert seed == (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
                3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def F(x,m):
    blocks = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks,m,twist=1))+((x[1]-1)%m,)

def red(x,m=p):
    return tuple(t%m for t in x)

def values(P,x,m):
    out = (0,)*m
    for a,c in P.items():
        w = 1
        for t,e in zip(x,a):
            w = w*pow(t,e,p)%p
        out = r.add(out,c,w)
    return red(out)

def forward(x,depth):
    m = p**depth
    f = F(x,p*m)
    assert not any(red(f,m))
    cols = []
    for j in range(32):
        fj = F(r.add(x,r.unit(32,j),m),p*m)
        cols.append(r.divide(red(r.add(fj,f,-1),p*m),m))
    return cols,r.divide(f,m)

cols0,c = forward(seed,1)
J0 = list(zip(*cols0))
K = r.Frame(J0,32)
step = K.solve(r.negative(c))
assert K.rank==27 and step is not None
y = red(r.add(seed,step,p),p*p)
assert not any(F(y,p*p))
rows = r.Frame(cols0,33).pivots
free = [i for i in range(32) if i not in K.pivots]
out = [i for i in range(33) if i not in rows]
U = r.Frame([[J0[i][j] for j in K.pivots] for i in rows],27)
assert U.rank==27 and free==[27,28,29,30,31]
assert out==[14,15,28,29,30,31]

def parent(a):
    return red(r.shift(y,K.right,a,p),p*p)

def graph(a,L):
    x = list(y)
    for j,t in zip(free,a):
        x[j] = (y[j]+p*t)%p**L
    for j in range(1,L):
        m = p**j
        f = F(x,p*m)
        step = U.solve(r.negative(r.divide(tuple(f[i] for i in rows),m)))
        for i,t in zip(K.pivots,step):
            x[i] = (x[i]+m*t)%p**L
    f = F(x,p**L)
    assert all(not f[i] for i in rows)
    assert red(x,p*p)==parent(a)
    return tuple(f[i] for i in out),tuple(x)

Q,_ = r.interpolate(lambda a:r.divide(graph(a,3)[0],p*p),5,2)
W = r.constant_translation(Q,5,6)
D = [(10,1,0,0,0),(0,0,9,1,0),(3,0,5,0,1)]
assert W.pivots==[0,2] and W.right==D
assert len(r.indices(5,2))==21

def lower(a):
    u = a[0]+a[1]-3*a[4]
    l = a[2]+2*a[3]-5*a[4]-3*u-7
    return red((3*l*l+3*u*l,8*l*l,0,0,0,0))

assert all(values(Q,a,6)==lower(a) for a in r.indices(5,2))

def b(x):
    return (x,0,3*x+7,0,0)

def aparam(v):
    x,m,e,s = v
    return r.shift(b(x),D,(m-3*x+5+2*s,s,e+2*m))

C,_ = r.interpolate(lambda v:r.divide(graph(aparam(v),4)[0],p**3),4,3)
assert len(r.indices(4,3))==35
for v in r.indices(4,3):
    x,m,e,s = v
    want = red((3*e*e+4*x*x*e+6*x*x*m,
                e*e*(8+3*e+2*m+x),8*e**3,0,0))
    assert values(C,v,6)[1:]==want
for m,e,s in r.indices(3,3):
    assert values(C,(0,m,e,s),6)[0]==e*(2+9*e+6*m)%p
for s in range(4):
    assert values(C,(1,0,0,s),6)[0]==(4+8*s*s)%p
for x in range(p):
    A = r.Frame(r.jacobian(Q,b(x),6),5)
    assert A.rank==int(bool(x))
    if x:
        assert tuple(map(tuple,A.left))==tuple(r.unit(6,j) for j in range(1,6))

def control(label,a,want,old_known=None):
    _,old = graph(a,3)
    assert not any(F(old,p**3))
    assert old_known is None or old==old_known
    cols,c = forward(old,3)
    J = r.Frame(list(zip(*cols)),32)
    assert J.rank==27
    step = J.solve(r.negative(c))
    assert (step is not None)==want
    if want:
        child = red(r.add(old,step,p**3),p**4)
        assert not any(F(child,p**4))
        print(label,"p4 child",child,r.digest(child))
    else:
        ell = next(v for v in J.left if r.dot(v,c)%p)
        assert all(r.dot(ell,col)%p==0 for col in cols)
        print(label,"p3 dead",old,r.digest(old),
              "left witness",[(j,t) for j,t in enumerate(ell) if t],
              "carry",r.dot(ell,c)%p)
    return red(old,p*p)

old_control = (1034,1,1082,292,34,82,957,1298,1193,723,195,867,448,1291,
               660,143,619,1107,826,989,1110,1120,1199,957,401,13,1198,
               9,6,80,0,0)
assert r.digest(old_control)=="4c6712a4ee09f8c39fff127612f4ebaf0cbe38da32beddc1f0be8697329c9333"
control("published rank zero",b(0),False,old_control)
control("translated rank zero",r.add(b(0),D[2]),True)

a = aparam((1,0,0,0))
carry = values(C,(1,0,0,0),6)
J = r.Frame(r.jacobian(Q,a,6),5)
h = J.solve(r.negative(carry))
assert h is not None and J.rank==1
aa = r.add(a,h,p)
first = control("rank one",aa,True)
second = control("same rank-one parent",r.add(aa,r.unit(5,J.pivots[0]),p),False)
assert first==second==parent(a)

print("base",y)
print("counts",1,p**5,p**9,p**12+(p-1)*p**10)
print("packet SHA256",
      r.digest(sorted((a,red(c)) for a,c in C.items() if any(red(c)))))
