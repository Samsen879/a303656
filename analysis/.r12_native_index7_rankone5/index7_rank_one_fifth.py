from hashlib import sha256
from itertools import product
from math import comb, factorial, prod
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

def forward(x,depth):
    m = p**depth
    f = F(x,p*m)
    assert not any(red(f,m))
    cols = []
    for j in range(32):
        fj = F(r.add(x,r.unit(32,j),m),p*m)
        cols.append(r.divide(red(r.add(fj,f,-1),p*m),m))
    return cols,r.divide(f,m)

cols,c = forward(seed,1)
J0 = list(zip(*cols))
K = r.Frame(J0,32)
step = K.solve(r.negative(c))
assert K.rank==27 and step is not None
y = red(r.add(seed,step,p),p*p)
assert not any(F(y,p*p))
rows = r.Frame(cols,33).pivots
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

def packet(fun,weights,cut,mod):
    d = len(weights)
    nodes = [a for a in r.indices(d,cut) if r.dot(a,weights)<=cut]
    vals = {a:fun(a) for a in nodes}
    width = len(vals[(0,)*d])
    out,falling = {},[(1,)]
    for i in range(cut):
        v = [0]*(i+2)
        for j,c in enumerate(falling[-1]):
            v[j] -= i*c
            v[j+1] += c
        falling.append(tuple(v))
    for a in nodes:
        c = (0,)*width
        box = list(product(*(range(e+1) for e in a)))
        for b in box:
            w = (-1)**(sum(a)-sum(b))*prod(comb(x,y) for x,y in zip(a,b))
            c = r.add(c,vals[b],w)
        divisor = prod(factorial(e) for e in a)
        c = red(r.add((0,)*width,c,pow(divisor,-1,mod)),mod)
        if any(c):
            for b in box:
                w = prod(falling[e][j] for e,j in zip(a,b))%mod
                if w:
                    out[b] = red(r.add(out.get(b,(0,)*width),c,w),mod)
    return {a:c for a,c in out.items() if any(c)},len(nodes)

D = [(10,1,0,0,0),(0,0,9,1,0),(3,0,5,0,1)]

def aparam(x,s):
    return r.shift((x,0,3*x+7,0,0),D,(5-3*x+2*s,s,0))

weights = (1,1,2,2,2,2,2)
H,n = packet(lambda v:r.divide(
    graph(r.add(aparam(v[0]+1,v[1]),v[2:],p),5)[0],p**3),
    weights,4,p*p)
assert n==60 and all(not c[j]%p for c in H.values() for j in range(1,6))

def evaluate(P,v,n,mod=p*p):
    out = (0,)*n
    for a,c in P.items():
        w = prod(pow(t,e,mod) for t,e in zip(v,a))%mod
        out = r.add(out,c,w)
    return red(out,mod)

def B(x,s):
    return 10+3*x+2*x*x+(2+9*x)*s+8*s*s

for v in r.indices(7,4):
    if r.dot(v,weights)>4:
        continue
    u,s,h0,h1,h2,h3,h4 = v
    x = u+1
    ell = -3*h0-3*h1+h2+2*h3+4*h4
    assert evaluate(H,v,6,p)[0]==x*(B(x,s)+3*ell)%p

def lead(x,s,t):
    t1,t2,t3,t4 = t
    return (5*B(x,s)-t1+4*t2-3*t3+5*t4,*t)

def kappa(x,s):
    return 1+7*x+5*x*x+(8+6*x)*s+2*s*s

def gate(v):
    u,s,*t = v
    return r.divide(evaluate(H,(u,s,*lead(u+1,s,t)),6)[1:],p)

C,_ = r.interpolate(gate,6,4)
assert len(r.indices(6,4))==210
for u,s,t1,t2,t3,t4 in r.indices(6,4):
    x = u+1
    want = (x*x*(9*(t1+t2)+3*t4+kappa(x,s))%p,0,0,0,0)
    assert evaluate(C,(u,s,t1,t2,t3,t4),5,p)==want

def digit(x,depth):
    cols,c = forward(x,depth)
    J = r.Frame(list(zip(*cols)),32)
    assert J.rank==27
    return J,c

X4 = (8184,1,2501,479,8592,4636,14069,3630,8332,1735,9897,504,2758,
      12654,3520,14399,5195,1679,3653,8216,2397,6103,11957,7986,4075,
      6327,9118,1329,28,113,0,0)
assert r.digest(X4)=="46581e5c8e038caabdcd9e78af3a002a129e5feded773f0abae728eb27d0771b"
assert red(X4,p*p)==parent(aparam(1,0))
J,c = digit(X4,4)
assert J.solve(r.negative(c)) is None
assert c[15]==2 and r.unit(33,15) in map(tuple,J.left)

def control(x,s,t,want):
    h = lead(x,s,t)
    c = evaluate(H,(x-1,s,*h),6)[0]
    correction = -r.divide((c,),p)[0]*pow(2*x,-1,p)%p
    h = r.add(h,r.unit(5,0),p*correction)
    _,v = graph(r.add(aparam(x,s),h,p),5)
    if want:
        assert F(v,p**5)==r.lin([r.unit(33,15)],(want*p**4,),33)
    else:
        assert not any(F(v,p**5))
    old = red(v,p**4)
    J,c = digit(old,4)
    step = J.solve(r.negative(c))
    assert (step is None)==bool(want)
    if want:
        assert c[15]==want and r.unit(33,15) in map(tuple,J.left)
        print("sole failed row 15",want,v,r.digest(v))
    else:
        child = red(r.add(old,step,p**4),p**5)
        assert not any(F(child,p**5))
        print("s",s,"p5 child",child,r.digest(child))
    return red(old,p*p)

assert control(1,0,(1,0,0,0),0)==parent(aparam(1,0))
no = control(1,1,(1,0,0,0),5)
yes = control(1,1,(9,0,0,0),0)
assert no==yes==parent(aparam(1,1))
parents = {parent(aparam(x,s)) for x in range(1,p) for s in range(p)}
assert len(parents)==110
print("matched parent",yes)
print("counts",len(parents),p**9,p**7,p**12,len(parents)*p**12)
print("gate digest",r.digest(sorted((a,red(c)) for a,c in C.items() if any(red(c)))))
