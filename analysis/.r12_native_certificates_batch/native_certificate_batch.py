from hashlib import sha256
from itertools import product
from pathlib import Path
import json, sys

import replay as r

p = 11
path = Path(sys.argv[1])
for name, digest in r.INPUT_HASHES.items():
    assert sha256((path/name).read_bytes()).hexdigest() == digest
sys.path.insert(0,str(path))
from ramified import residual, k

assert tuple(k) == (1740,1722,1688,1362)
catalog = json.loads((path/"final_cpp_canonical.json").read_bytes())
seeds = {
    6:(0,1,0,10,0,6,0,3,0,2,0,6,0,6,0,10,0,8,0,0,0,7,0,4,0,2,0,7,0,0,0,5),
    7:(0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)
}

def red(x,m=p):
    return tuple(t%m for t in x)

def F(x,m):
    rows = [[k[j]]+list(x[8*j:8*j+8]) for j in range(4)]
    return tuple(residual(rows,m,twist=1))+((x[1]-1)%m,)

def differences(x,d):
    m = p**d
    f = F(x,p*m)
    assert not any(red(f,m))
    columns = []
    for j in range(32):
        g = F(r.add(x,r.unit(32,j),m),p*m)
        columns.append(r.divide(red(r.add(g,f,-1),p*m),m))
    return columns,r.divide(f,m)

def digit(x,d):
    cols,c = differences(x,d)
    return r.Frame(list(zip(*cols)),32),c

def native(index):
    x = tuple(t for row in catalog[index][0] for t in row[1:])
    assert x==seeds[index] and not any(F(x,p))
    cols,c = differences(x,1)
    matrix = list(zip(*cols))
    J = r.Frame(matrix,32)
    step = J.solve(r.negative(c))
    assert step is not None
    y = red(r.add(x,step,p),p*p)
    assert not any(F(y,p*p))
    rows = r.Frame(cols,33).pivots
    out = [j for j in range(33) if j not in rows]
    free = [j for j in range(32) if j not in J.pivots]
    U = r.Frame([[matrix[i][j] for j in J.pivots] for i in rows],J.rank)
    assert U.rank==J.rank

    def graph(a):
        x = list(y)
        for j,t in zip(free,a):
            x[j] = (y[j]+p*t)%p**3
        for m in (p,p*p):
            val = F(x,p*m)
            step = U.solve(r.negative(r.divide(tuple(val[j] for j in rows),m)))
            for j,t in zip(J.pivots,step):
                x[j] = (x[j]+m*t)%p**3
        f = F(x,p**3)
        assert all(not f[j] for j in rows)
        assert red(x,p*p)==red(r.shift(y,J.right,a,p),p*p)
        return red(r.divide(tuple(f[j] for j in out),p*p)),tuple(x)

    n = len(free)
    G,_ = r.interpolate(lambda a:graph(a)[0],n,2)
    return n,out,{a:red(c) for a,c in G.items() if any(red(c))},graph

def clean(P):
    return {a:c%p for a,c in P.items() if c%p}

def times_monomial(P,b):
    return {tuple(u+v for u,v in zip(a,b)):c for a,c in P.items()}

def combine(seq):
    out = {}
    for P,c in seq:
        for a,t in P.items():
            out[a] = out.get(a,0)+c*t
    return clean(out)

def unit_certificate(polys,n,limit):
    zero = (0,)*n
    for degree in range(limit+1):
        tags = [(j,a) for j,P in enumerate(polys)
                if P and max(map(sum,P))<=degree
                for a in r.indices(n,degree-max(map(sum,P)))]
        lifted = [times_monomial(polys[j],a) for j,a in tags]
        mons = sorted({zero}.union(*(set(P) for P in lifted)))
        M = r.Frame([[P.get(a,0) for P in lifted] for a in mons],len(tags))
        cfg = M.solve(tuple(int(a==zero) for a in mons))
        if cfg is not None:
            assert combine(zip(lifted,cfg)) == {zero:1}
            return degree,[(j,a,c%p) for (j,a),c in zip(tags,cfg) if c%p]
    return None

def univ_certificate(polys,axes):
    mons = sorted(set().union(*(set(P) for P in polys)))
    for j in axes:
        off = [a for a in mons if sum(a)!=a[j]]
        W = r.Frame([[P.get(a,0) for P in polys] for a in off],len(polys))
        for vec in W.right:
            lead = next(t for t in vec if t)
            vec = tuple(t*pow(lead,-1,p)%p for t in vec)
            Q = combine(zip(polys,vec))
            if not Q or max(map(sum,Q))==0:
                continue
            assert all(sum(a)==a[j] for a in Q)
            q = {(a[j],):c for a,c in Q.items()}
            limit = p+max(a[0] for a in q)-1
            cert = unit_certificate([q,{(p,):1,(1,):p-1}],1,limit)
            if cert is not None:
                return j,vec,q,cert
    return None

ns = next(j for j in range(1,p) if pow(j,(p-1)//2,p)==p-1)
field = list(product(range(p),repeat=2))

def emul(a,b):
    return ((a[0]*b[0]+ns*a[1]*b[1])%p,
            (a[0]*b[1]+a[1]*b[0])%p)

def eval_ext(P,x):
    u = v = 0
    for a,c in P.items():
        t = (c,0)
        for y,e in zip(x,a):
            for _ in range(e):
                t = emul(t,y)
        u += t[0]
        v += t[1]
    return u%p,v%p

def extension(polys,n,axes,line,budget=20000):
    choices = {j:field for j in axes}
    if line is not None:
        j,_,q,_ = line
        choices[j] = [a for a in field if eval_ext(q,[a])==(0,0)]
    work = 1
    for v in choices.values():
        work *= len(v)
    if work>budget:
        return None
    found = []
    for y in product(*(choices[j] for j in axes)):
        x = [(0,0)]*n
        for j,v in zip(axes,y):
            x[j] = v
        if all(eval_ext(P,x)==(0,0) for P in polys):
            found.append(tuple(x))
    return found

def classify(G,ids,n,limit=4):
    m = len(ids)
    assert all(sum(a)<=2 and len(c)==m for a,c in G.items())
    W = r.constant_translation(G,n,m)
    axes = W.pivots
    roots = list(r.axis_roots(G,m,n,axes))
    if roots:
        return "F11",len(roots)*p**len(W.right),roots[0]
    polys = [clean({a:c[j] for a,c in G.items()}) for j in range(m)]
    cert = unit_certificate(polys,n,limit)
    if cert is not None:
        degree,terms = cert
        return "closure-empty",0,degree,[(ids[j],a,c) for j,a,c in terms]
    line = univ_certificate(polys,axes)
    ext = extension(polys,n,axes,line)
    if not ext:
        return "undecided-over-closure",0,line
    assert any(v[1] for v in ext[0])
    return "field-only",0,line,ext[0],len(ext)*(p*p)**len(W.right)

n,out,G,graph = native(6)
assert n==3 and out==[28,29,30,31]
assert len(r.indices(n,2))==10
results = {}
for mask in range(1,1<<len(out)):
    ix = [j for j in range(len(out)) if mask>>j&1]
    ids = tuple(out[j] for j in ix)
    gate = {a:tuple(c[j] for j in ix) for a,c in G.items()}
    results[ids] = classify(gate,ids,n)
print("index 6 mask categories",{m:res[0] for m,res in results.items()})
assert sum(x[0]=="F11" for x in results.values())==11
assert sum(x[0]=="field-only" for x in results.values())==1
assert sum(x[0]=="closure-empty" for x in results.values())==3

pair = results[(29,31)]
assert pair[:2]==("field-only",0)
assert pair[2][:3]==(1,(1,6),{(0,):10,(1,):2,(2,):5})
assert pair[-1]==4*p*p
full = results[(28,29,30,31)]
assert full[:3]==("closure-empty",0,3)
assert all(results[ids][:3]==("closure-empty",0,4)
           for ids in ((28,29,31),(29,30,31)))
print("index 6 pair",pair)
print("index 6 full",full)

for a,j,want in (((0,3,0),29,6),((0,2,0),31,2)):
    _,x = graph(a)
    assert F(x,p**3)==r.lin([r.unit(33,j)],(p*p*want,),33)
    J,carry = digit(red(x,p*p),2)
    assert J.rank==29 and J.solve(r.negative(carry)) is None
    print("index 6 sole failing row",j,want,x,r.digest(x))

n,out,G,graph = native(7)
assert n==5 and out==[14,15,28,29,30,31]
assert len(r.indices(n,2))==21
W = r.constant_translation(G,n,len(out))
result = classify(G,tuple(out),n)
assert result[:2]==("F11",p**4) and W.rank==2
_,x = graph(result[2])
assert not any(F(x,p**3))
J,carry = digit(red(x,p*p),2)
step = J.solve(r.negative(carry))
assert J.rank==27 and step is not None
child = red(r.add(red(x,p*p),step,p*p),p**3)
assert not any(F(child,p**3))
print("index 7",W.pivots,"counts",1,p**5,p**9)
print("index 7 positive",child,r.digest(child))

def wire(res):
    if res[0]!="field-only":
        return res
    j,c,q,proof = res[2]
    return res[:2]+((j,c,sorted(q.items()),proof),)+res[3:]

print("batch digest",
      r.digest([(ids,wire(res)) for ids,res in results.items()]+[(7,result)]))
