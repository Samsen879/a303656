from collections import Counter
from hashlib import sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import json, sys

import replay as r
import sixth121 as s

p = 11
z = lambda n: (0,) * n
red = lambda x, m=p: tuple(t % m for t in x)
path = Path(sys.argv[1])
for name, digest in r.INPUT_HASHES.items():
    assert sha256((path / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(path))
from ramified import residual, k

def F(x, m):
    rows = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(rows, m, twist=1)) + ((x[2]-1) % m,)

assert tuple(k) == (1740,1722,1688,1362)
catalog = json.loads((path / "final_cpp_canonical.json").read_bytes())
x0 = tuple(t for row in catalog[1][0] for t in row[1:])
S, y = r.initial_chart(F, x0)
J = s.central_jet(F, x0, p)
cols = S.pivots
rows = r.Frame(list(zip(*J)), 33).pivots
free = [i for i in range(32) if i not in cols]
out = [i for i in range(33) if i not in rows]
U = r.Frame([[J[i][j] for j in cols] for i in rows], 27)
assert U.rank == 27
assert free == [27,28,29,30,31] and out == [14,15,28,29,30,31]
a, d, e = (0,0,6,1,2), (0,1,3,1,9), (1,0,3,9,9)

def A(u):
    return r.shift(a, (d,e), (u,10-u))

def raw(u, h, level):
    x = list(y)
    for j, t in zip(free, r.add(A(u), h, p)):
        x[j] = (y[j]+p*t) % p**level
    for j in range(1, level):
        m = p**j
        f = F(x, p*m)
        step = U.solve(r.negative(r.divide(tuple(f[i] for i in rows), m)))
        for i, t in zip(cols, step):
            x[i] = (x[i]+m*t) % p**level
    f = F(x, p**level)
    assert all(not f[i] for i in rows)
    return tuple(f[i] for i in out), tuple(x)

def packet(fun, weights, cut, modulus):
    dim = len(weights)
    nodes = [a for a in r.indices(dim, cut) if r.dot(a, weights) <= cut]
    vals = {a: fun(a) for a in nodes}
    width = len(vals[z(dim)])
    coeff = {}
    falling = [(1,)]
    for i in range(cut):
        v = [0]*(i+2)
        for j, c in enumerate(falling[-1]):
            v[j] -= i*c
            v[j+1] += c
        falling.append(tuple(v))
    for a in nodes:
        c = z(width)
        for b in product(*(range(e+1) for e in a)):
            weight = (-1)**(sum(a)-sum(b))
            for x, y in zip(a,b):
                weight *= comb(x,y)
            c = r.add(c, vals[b], weight)
        unit = 1
        for e in a:
            unit = unit*factorial(e) % modulus
        c = red(r.add(z(width), c, pow(unit,-1,modulus)), modulus)
        if not any(c):
            continue
        for b in product(*(range(e+1) for e in a)):
            weight = 1
            for e, j in zip(a,b):
                weight = weight*falling[e][j] % modulus
            if weight:
                coeff[b] = red(r.add(coeff.get(b,z(width)),c,weight),modulus)
    return {a:c for a,c in coeff.items() if any(c) or a == z(dim)}, len(nodes)

H, nodes = packet(lambda a: r.divide(raw(a[0],a[1:],7)[0],p**4),
                  (1,2,2,2,2,2), 6, p**3)
assert nodes == 112
assert all(not any(red(c,p*p)) for a,c in H.items() if sum(a[1:]) == 3)
j29 = out.index(29)
assert all(c[j29] % p**2 == 0 for c in H.values())

def specialize(u):
    P = {}
    for a, c in H.items():
        b = a[1:]
        P[b] = red(r.add(P.get(b,z(6)),c,pow(u,a[0],p**3)),p**3)
    return P

def quotient(Q, dim, width):
    D = r.constant_translation(Q,dim,width)
    return D, list(r.axis_roots(Q,width,dim,D.pivots))

def check(u, h, t, kind):
    hfull = r.add(h,t,p)
    f, x = raw(u,hfull,7)
    orig = F(x,p**7)
    assert not any(F(x,p**6))
    assert (not any(orig)) == (kind == "positive")
    assert red(x,p*p) == red(r.shift(y,S.right,A(u),p),p*p)
    predicted = r.add(z(6),s.peval(specialize(u),hfull),p**4)
    assert red(f,p**7) == red(predicted,p**7)
    if kind == "negative":
        assert r.digest(red(x,p**6)) == (
            "3f6698c023992a2c1083099dca01791792b131d5d2ac121012dba3067f075233")
    J = r.Frame(s.central_jet(F,x,p),32)
    carry = r.divide(orig,p**6)
    assert J.rank == 27
    assert (J.solve(r.negative(carry)) is not None) == (kind == "positive")
    print(kind,"h0",h,"t",t,"x",x,"carry",
          [(i,v) for i,v in enumerate(carry) if v],r.digest(x))

ledger, controls = [], set()
for u in range(p):
    P = specialize(u)
    Q = {a:red(c) for a,c in P.items() if any(red(c))}
    W, bb = quotient(Q,5,6)
    assert W.rank == 2 and len(bb) == p
    quad = {a:c for a,c in Q.items() if sum(a) == 2}
    hist, details = Counter(), []
    n6 = n7 = 0
    for b in bb:
        J = r.Frame(list(zip(*s.derivative(Q,b))),5)
        T = {a:r.matvec(J.left,r.divide(c,p))
             for a,c in s.restrict(P,b,W.right).items()}
        V, ww = quotient(T,len(W.right),len(J.left))
        n6 += len(ww)*p**(len(V.right)+15-J.rank)
        if J.rank == 1:
            assert V.rank == 1 and len(ww) == 2
            veto = []
            directions = [r.lin(W.right,v,5) for v in V.right]
            for w0 in ww:
                h = r.shift(b,W.right,w0)

                def C(l):
                    return s.peval(P,r.shift(h,directions,l))[j29]//p**2 % p

                value = C(z(2))
                assert value and all(C(l) == value for l in r.indices(2,3))
                veto.append(value)
                if u == 0 and "negative" not in controls:
                    rhs = r.negative(r.divide(red(s.peval(P,h),p*p),p))
                    t = J.solve(rhs)
                    assert t is not None
                    check(u,h,t,"negative")
                    controls.add("negative")
            assert sum(veto) % p == 0
            hist["rank-one planes"] += 2
            details.append((b,tuple(veto)))
        else:
            assert J.rank == 0 and V.rank == 2 and len(ww) == 11
            for w0 in ww:
                for v in product(range(p),repeat=len(V.right)):
                    h = r.shift(b,W.right,r.shift(w0,V.right,v))
                    gate = quad.copy()
                    gate[z(5)] = r.divide(red(s.peval(P,h),p**3),p**2)
                    for j, c in enumerate(s.derivative(P,h)):
                        gate[r.unit(5,j)] = r.divide(red(c,p*p),p)
                    R, tt = quotient(gate,5,6)
                    hist[R.rank,len(tt)] += 1
                    n7 += len(tt)*p**(len(R.right)+15)
                    details.append((b,h,R.rank,len(tt)))
                    if u == 0 and tt and "positive" not in controls:
                        check(u,h,tt[0],"positive")
                        controls.add("positive")
    assert hist == {"rank-one planes":20,(3,22):110,(2,11):11}
    assert (n6,n7) == (31*p**16,31*p**19)
    X = red(r.shift(y,S.right,A(u),p),p*p)
    assert raw(u,z(5),2)[1] == X
    ledger.append((u,X,n6,n7,details))

assert len({row[1] for row in ledger}) == 11
assert controls == {"positive","negative"}
print("parent line",ledger[0][1],red(r.lin(S.right,r.add(d,e,-1),32)))
print("nodes",nodes)
print("counts",Counter((row[2],row[3]) for row in ledger))
print("digest",r.digest(ledger))
