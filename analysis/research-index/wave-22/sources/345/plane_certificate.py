from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha1
from io import StringIO
from itertools import product
from pathlib import Path
from types import ModuleType
import json
import sys
import replay as r
import sixth121 as s

path, srcdir = map(Path, sys.argv[1:3])
manifest = {
    "close_remaining.py": "2a6fd7676c6d96b986f90215a18fa7884586ab8f",
    "bridge.py": "63ea51bdcb948c53f08fc57c0272bdc6d4338790",
    "slice_transition.py": "33f2d56322b57c2c852074df82c144221c2da2c0",
    "eighth_transition.py": "37e256d49885a92f7c6ebf06931f21fd753809ba",
    "native_transition.py": "60c94dd6721682b0ae820b48f2e0a7811c2a0c33",
    "q4_tenth.py": "d364deb3af34236164eca773568058f852dbd481",
    "q8_ninth.py": "23757b912d54d329ab5ad2f7f739bb98e6d48224",
    "q8_tenth.py": "97d6dcdb3b1027297048dd1f983f60e64c2a7413",
}

def source(name):
    data = (srcdir / name).read_bytes()
    if name in manifest:
        blob = b"blob " + str(len(data)).encode() + b"\0" + data
        assert sha1(blob).hexdigest() == manifest[name]
    return data.decode()

def library(name, body):
    module = ModuleType(name)
    sys.modules[name] = module
    exec(compile(body, name + ".py", "exec"), module.__dict__)
    return module

sys.argv = ["plane_certificate.py", str(path)]
library("q4_tenth", source("q4_tenth.py").split("\nlines=", 1)[0])
library("q8_ninth", source("q8_ninth.py"))
from q4_tenth import A, B, C, F, T, p, red, x1, z
from ramified import residual, k

def unit_graph(F, X, level):
    A = s.central_jet(F, X, p)
    ic = r.Frame(A, 32).pivots
    ir = r.Frame(list(zip(*A)), 33).pivots
    U = r.Frame([[A[i][j] for j in ic] for i in ir], len(ic))
    assert U.rank == len(ic) == len(ir)
    fc = [j for j in range(32) if j not in ic]
    fr = [i for i in range(33) if i not in ir]

    def raw(t):
        x = list(X)
        for j, v in zip(fc, t):
            x[j] = (X[j] + p*p*v) % p**level
        for e in range(2, level):
            m = p**e
            f = F(x, p*m)
            u = U.solve(r.negative(r.divide(tuple(f[i] for i in ir), m)))
            for j, v in zip(ic, u):
                x[j] = (x[j] + m*v) % p**level
        f = F(x, p**level)
        assert all(not f[i] for i in ir)
        return tuple(f[i] for i in fr), tuple(x)

    return raw, fc, fr

def quotient(poly, d, m):
    K = r.constant_translation(poly, d, m)
    return K, list(r.axis_roots(poly, m, d, K.pivots))

def first6(X):
    raw, fc, fr = unit_graph(F, X, 6)
    assert (len(fc), len(fr)) == (7, 8)
    P = s.poly2(lambda t: r.divide(raw(tuple(t))[0], p**4), 7, p*p)
    D, roots = quotient({a: red(v) for a, v in P.items()}, 7, 8)
    assert len(roots) == p*p and len(D.right) == 4
    n6 = 0
    for a in roots:
        J = r.Frame(list(zip(*s.derivative(P, a))), 7)
        E = {b: r.matvec(J.left, r.divide(v, p))
             for b, v in s.restrict(P, a, D.right).items()}
        U, rr = quotient(E, 4, len(J.left))
        n6 += len(rr)*p**(len(U.right)+21-J.rank)
    return len(roots)*p**18, n6, raw, roots[0]

def terminal(F, x, e):
    assert not any(F(x, p**(e-1)))
    J = r.Frame(s.central_jet(F, x, p), 32)
    c = r.divide(F(x, p**e), p**(e-1))
    assert any(c) and J.solve(r.negative(c)) is None
    return [(i, v) for i, v in enumerate(c) if v]

actual, seen, charts = {}, {}, {}
N6 = (2*p**23,p**25,2*p**23,0,p**24,0,p**23,p**24,p**24,p**23,0)
for q, alpha in product(range(p), repeat=2):
    beta = (q+3*alpha) % p
    X = red(r.shift(x1, T.right, r.shift(A, [B,C], (alpha,beta)), p), p*p)
    assert not any(F(X, p*p))
    n5, n6, raw, a = first6(X)
    assert (n5,n6) == (p**20,N6[q])
    actual[q,alpha] = X
    if (q,alpha) == (3,0):
        _, x = raw(a)
        print("fail6", x, terminal(F,x,6))
assert len(set(actual.values())) == p*p

def observe(q, alpha, X, tag, n):
    key = q,alpha
    assert tuple(X) == actual[key]
    group = seen.setdefault(key,{})
    assert tag not in group
    group[tag] = n

def chart(tag, X, value):
    group = charts.setdefault((tag,tuple(X)),set())
    assert value not in group
    group.add(value)

def cosets(points, L):
    k, = r.Frame(L,7).right
    rows = []
    for t in points:
        v = red(t)
        rows.append((v,r.dot(k,r.divide(r.add(t,v,-1),p))%p))
    assert len(set(rows)) == 121
    return tuple(k),tuple(sorted(rows))

def physical(restore, b, D):
    a = red(restore(b),p*p)
    ds = [red(r.divide(r.add(red(restore(r.add(b,v)),p*p),a,-1),p))
          for v in D]
    assert r.Frame(ds,7).rank == 2
    return tuple(sorted(red(r.shift(a,ds,w,p),p*p)
                        for w in product(range(p),repeat=2)))

def eighth_line(q,X,records):
    if q == 4:
        for w,t,rho,n,gap in records:
            if n:
                chart("4-eight",X,tuple(t))

def env():
    return dict(__name__="__main__",observe=observe,chart=chart,
                cosets=cosets,physical=physical,eighth_line=eighth_line)

def hook(body, anchor, call):
    lines = body.splitlines()
    i, = [i for i,line in enumerate(lines) if line.strip()==anchor]
    line = lines[i]
    lines.insert(i+1,line[:len(line)-len(line.lstrip())]+call)
    return "\n".join(lines)+"\n"

def replay(name, hooks, extra=()):
    body = source(name)
    for anchor,call in hooks:
        body = hook(body,anchor,call)
    sys.argv = [name,str(path),*extra]
    with redirect_stdout(StringIO()):
        exec(compile(body,name,"exec"),env())

replay("bridge.py",[
    ("bundle.append((alpha,X,c,v0,K.right,Q,proof))",
     "observe(1,alpha,X,'bridge',p**29)"),
    ("bundle.append((alpha,X,c,v0,K.right,Q,proof))",
     "chart('1-bridge',X,cosets([t for _,t in reps],L))"),
])
replay("close_remaining.py",[
    ("witnesses.append(x9)","observe(1,alpha,X,'close',x9)"),
    ("witnesses.append(x9)",
     "chart('1-close',X,cosets([plane((i,j)) for i in range(p) for j in range(p)],[r.divide(h,p) for h in H[:6]]))"),
],("--all",))
replay("slice_transition.py",[
    ("ledger.append((q,alpha,X,rec))","observe(q,alpha,X,'seven',expected7[q])"),
])
replay("eighth_transition.py",[
    ("ledger.append((q,alpha,X,records))","observe(q,alpha,X,'eight',n8)"),
    ("ledger.append((q,alpha,X,records))","eighth_line(q,X,records)"),
])
replay("native_transition.py",[
    ("ledger.append(record)","observe(q,alpha,X,'next',record[-1])"),
    ("t=r.shift(a,W,(i,lines[alpha]))","chart('4-nine',X,red(t))"),
])
replay("q4_tenth.py",[
    ("ledger.append((alpha,X,data))","observe(4,alpha,X,'ten',n*p**32)"),
    ("t=r.shift(a,W,(i,lines[alpha]))","chart('4-ten',X,red(t))"),
])
replay("q8_ninth.py",[
    ("ledger.append((alpha,X,record))","observe(8,alpha,X,'nine',n9)"),
    ("newcounts[rho,True]+=1","chart('8-nine',X,physical(restore,b,D))"),
])
replay("q8_tenth.py",[
    ("ledger.append((alpha,X,record))","observe(8,alpha,X,'close',0)"),
    ("record.append((ij,b,D,cols,L,off,gap,sorted(Q.items())))",
     "chart('8-ten',X,physical(restore,b,D))"),
])

def independent_pivot(Q,d,mod):
    m = len(Q[z(d)])
    i,j = next((i,j) for j in range(d) for i in range(m)
               if Q.get(r.unit(d,j),z(m))[i]%p)
    ai = pow(Q[r.unit(d,j)][i],-1,p)
    terms = [(tuple((k,e) for k,e in enumerate(b) if e),v[i])
             for b,v in Q.items() if v[i]]
    def root(u):
        y = list(u)
        y.insert(j,0)
        scale = 1
        while scale < mod:
            value = 0
            for powers,c in terms:
                for k,e in powers:
                    c *= y[k]**e
                value += c
            assert value%scale == 0
            y[j] += scale*(-(value//scale)*ai%p)
            scale *= p
        return tuple(y)
    def point(u):
        v = red(s.peval(Q,root(u)),mod)
        assert not v[i]
        return r.divide(v[:i]+v[i+1:],p)
    return point,root,i

defs,tail = source("q4_eleventh.py").split("\nlines=",1)
ctx = env()
exec(compile(defs,"q4_eleventh.py","exec"),ctx)
newton = ctx["packet5"]

def signed_packet(fn,d,q):
    data = newton(lambda t:fn(tuple(-u for u in t)),d,q)
    return {a:red(((-1)**sum(a)*u for u in v),q) for a,v in data.items()}

ctx.update(packet5=signed_packet,pivot=independent_pivot)
tail = hook("lines="+tail,"ledger.append((alpha,X,record))",
            "observe(4,alpha,X,'close',0)")
tail = hook(tail,"t=r.shift(a,W,(i,lines[alpha]))",
            "chart('4-eleven',X,red(t))")
exec(compile(tail,"q4_eleventh.py","exec"),ctx)
assert r.digest(ctx["ledger"]) == "cdbde5dec1bdf825a2668282d05f9e08faf522e1e02ee10b009808c5b298de59"

def same(X,tags,n):
    groups = [charts[tag,X] for tag in tags]
    assert len(groups[0])==n and all(v==groups[0] for v in groups)
    return groups[0]

for alpha in range(p):
    same(actual[1,alpha],("1-bridge","1-close"),1)
    same(actual[4,alpha],("4-eight","4-nine","4-ten","4-eleven"),11)
    planes = same(actual[8,alpha],("8-nine","8-ten"),22)
    assert len({t for plane in planes for t in plane})==22*p*p

depth = (7,10,7,6,11,6,7,8,10,7,6)
last = (2*p**23,None,2*p**23,p**20,12*p**35,p**20,p**23,p**28,2*p**32,p**23,p**20)
need = {
    0:{"seven":0},1:{"bridge":p**29},2:{"seven":0},3:{},
    4:{"seven":p**27,"eight":p**30,"next":12*p**32,"ten":12*p**35,"close":0},
    5:{},6:{"seven":0},7:{"seven":p**28,"next":0},
    8:{"seven":21*p**26,"eight":2*p**30,"nine":2*p**32,"close":0},
    9:{"seven":0},10:{},
}
ledger = []
for (q,alpha),X in sorted(actual.items()):
    evidence = seen.get((q,alpha),{}).copy()
    if q == 1:
        x = evidence.pop("close")
        assert red(x,p*p)==X
        carry = terminal(F,x,10)
        if alpha == 0:
            print("fail10",x,carry)
    assert evidence==need[q]
    ledger.append((q,alpha,(q+3*alpha)%p,X,depth[q],last[q]))
print("aggregate",Counter(v[4] for v in ledger),r.digest(ledger))
for row in ledger:
    print("parent",row)

# Transfer to native index 1 with its own gauge and literal parent.
catalog = json.loads((path/"final_cpp_canonical.json").read_bytes())
x0 = tuple(x for row in catalog[1][0] for x in row[1:])
assert next(i for i,v in enumerate(x0) if v)==2 and x0[2]==1

def F1(x,m):
    rows = [[k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(rows,m,twist=1))+((x[2]-1)%m,)

X = (110,66,1,0,13,83,77,11,85,26,56,95,52,35,66,44,
     62,81,115,105,45,80,99,66,26,40,90,59,110,85,11,55)
assert red(X)==x0 and not any(F1(X,p*p))
raw,fc,fr = unit_graph(F1,X,5)
assert len(fc)==5
G = s.poly2(lambda t:r.divide(raw(tuple(t))[0],p**4),5,p)
j = fr.index(28)
assert all(v[j]==(0 if sum(a) else 8) for a,v in G.items())
_,x = raw(z(5))
print("index1 terminal",X,p**10,0,x,terminal(F1,x,5))
print("transfer digest",r.digest((X,fc,fr,sorted(G.items()))))

y = (120879,48587,1,51183,13345,126561,143154,94622,160498,140386,
     8570,103792,142194,93942,135971,144232,18267,31728,87136,36614,149392,
     61746,142780,143022,57952,42258,33552,3469,308,8,99,0)
assert red(y)==x0 and red(y,p*p)!=X and not any(F1(y,p**5))
print("index1 positive",y,r.digest(y))
