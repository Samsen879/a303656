from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys

import replay as r

p = 11
path = Path(sys.argv[1])
for name, digest in r.INPUT_HASHES.items():
    assert sha256((path / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(path))
from ramified import residual, k

assert tuple(k) == (1740,1722,1688,1362)
catalog = json.loads((path / "final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in catalog[6][0] for t in row[1:])
assert seed == (0,1,0,10,0,6,0,3,0,2,0,6,0,6,0,10,
                0,8,0,0,0,7,0,4,0,2,0,7,0,0,0,5)

def F(x, m):
    rows = [[k[j]] + list(x[8*j:8*j+8]) for j in range(4)]
    return tuple(residual(rows, m, twist=1)) + ((x[1]-1) % m,)

def red(x, m=p):
    return tuple(t % m for t in x)

def forward(x, power):
    m = p**power
    f = F(x, p*m)
    assert not any(red(f, m))
    cols = []
    for j in range(32):
        g = F(r.add(x, r.unit(32,j), m), p*m)
        cols.append(r.divide(red(r.add(g,f,-1), p*m), m))
    return list(zip(*cols)), r.divide(f,m)

assert not any(F(seed,p))
J,c = forward(seed,1)
frame = r.Frame(J,32)
step = frame.solve(r.negative(c))
assert step is not None and frame.rank == 29
y = red(r.add(seed,step,p),p*p)
assert not any(F(y,p*p))
cols = frame.pivots
rows = r.Frame(list(zip(*J)),33).pivots
free = [i for i in range(32) if i not in cols]
out = [i for i in range(33) if i not in rows]
U = r.Frame([[J[i][j] for j in cols] for i in rows],29)
assert U.rank == 29
assert free == [28,29,30] and out == [28,29,30,31]

def parent(a):
    return red(r.shift(y,frame.right,a,p),p*p)

def graph3(a):
    x = list(y)
    for j,h in zip(free,a):
        x[j] = (y[j]+p*h)%p**3
    for e in (1,2):
        m = p**e
        f = F(x,p*m)
        d = U.solve(r.negative(r.divide(tuple(f[i] for i in rows),m)))
        for j,h in zip(cols,d):
            x[j] = (x[j]+m*h)%p**3
    f = F(x,p**3)
    assert all(not f[i] for i in rows)
    assert red(x,p*p) == parent(a)
    return r.divide(tuple(f[i] for i in out),p*p),tuple(x)

assert len(r.indices(3,2)) == 10
G,_ = r.interpolate(lambda a:graph3(a)[0],3,2)
expect = {
    (0,0,0):(0,1,0,7),
    (0,1,0):(0,8,0,10),
    (0,2,0):(0,4,0,2),
    (1,0,0):(8,0,10,0),
    (1,1,0):(8,0,4,0),
    (2,0,0):(0,4,0,3),
}
assert {e:red(c) for e,c in G.items() if any(red(c))} == expect
signed,_ = r.interpolate(lambda a:graph3(tuple(-t for t in a))[0],3,2)
assert {e:red((-1)**sum(e)*t for t in c)
        for e,c in signed.items() if any(red(c))} == expect

combo = {e:(c[1]-5*c[3])%p for e,c in expect.items()}
assert {e:c for e,c in combo.items() if c} == {
    (0,0,0):10,(0,1,0):2,(0,2,0):5}
assert pow(2,(p-1)//2,p) == p-1

def g(a,b):
    return red((8*a*(1+b),1+8*b+4*b*b+4*a*a,
                a*(10+4*b),7+10*b+2*b*b+3*a*a))

omit = tuple(sum(all(t==0 for i,t in enumerate(g(a,b)) if i!=j)
                 for a,b in product(range(p),repeat=2))
             for j in range(4))
assert omit == (0,1,0,2)

for a,j,d in (((0,3,0),29,6),((0,2,0),31,2)):
    _,x = graph3(a)
    P = parent(a)
    assert not any(F(P,p*p))
    assert F(x,p**3) == r.lin([r.unit(33,j)],(p*p*d,),33)
    jac,c = forward(P,2)
    lift = r.Frame(jac,32)
    assert lift.rank == 29 and lift.solve(r.negative(c)) is None
    ell = next(v for v in lift.left if v[j]%p)
    ell = red(t*pow(ell[j],-1,p) for t in ell)
    assert all(r.dot(ell,col)%p==0 for col in zip(*jac))
    assert r.dot(ell,c)%p == d
    print("control",j,d,"parent",P,"near miss",x,r.digest(x))
    print("left witness",[(i,t) for i,t in enumerate(ell) if t])

print("base",y,"kernel",frame.right)
print("full counts",1,p**3,0)
print("row deletions",tuple(n*p**4 for n in omit))
print("packet digest",r.digest(sorted(expect.items())))
