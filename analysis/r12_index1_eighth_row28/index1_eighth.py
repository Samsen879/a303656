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
    assert sha256((path/name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(path))
from ramified import residual, k

def F(x, m):
    rows = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(rows, m, twist=1)) + ((x[2]-1) % m,)

assert tuple(k) == (1740,1722,1688,1362)
catalog = json.loads((path/"final_cpp_canonical.json").read_bytes())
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

def A(u):
    return r.shift((0,0,6,1,2), ((0,1,3,1,9),(1,0,3,9,9)), (u,10-u))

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
    nodes = [a for a in r.indices(dim,cut) if r.dot(a,weights) <= cut]
    vals = {a:fun(a) for a in nodes}
    width = len(vals[z(dim)])
    coeff, falling = {}, [(1,)]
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
            c = r.add(c,vals[b],weight)
        unit = 1
        for e in a:
            unit = unit*factorial(e) % modulus
        c = red(r.add(z(width),c,pow(unit,-1,modulus)),modulus)
        if not any(c):
            continue
        for b in product(*(range(e+1) for e in a)):
            weight = 1
            for e, j in zip(a,b):
                weight = weight*falling[e][j] % modulus
            if weight:
                coeff[b] = red(r.add(coeff.get(b,z(width)),c,weight),modulus)
    return {a:c for a,c in coeff.items() if any(c) or a == z(dim)}, len(nodes)

H, nodes = packet(lambda a:r.divide(raw(a[0],a[1:],8)[0],p**4),
                  (1,2,2,2,2,2),7,p**4)
assert nodes == 168
assert all(not any(red(c,p*p)) for a,c in H.items() if sum(a[1:]) == 3)
i28, i29 = out.index(28), out.index(29)
assert all(c[i29] % p**2 == 0 for c in H.values())

def specialize(u):
    P = {}
    for a, c in H.items():
        b = a[1:]
        P[b] = red(r.add(P.get(b,z(6)),c,pow(u,a[0],p**4)),p**4)
    return P

def quotient(Q, dim, width):
    D = r.constant_translation(Q,dim,width)
    return D, list(r.axis_roots(Q,width,dim,D.pivots))

def check(u, h, t, eta, kind):
    g = r.add(r.add(h,t,p),eta,p*p)
    f, x = raw(u,g,8)
    F8 = F(x,p**8)
    carry = r.divide(F8,p**7)
    assert not any(F(x,p**7))
    assert (not any(F8)) == (kind == "positive")
    assert red(x,p*p) == red(r.shift(y,S.right,A(u),p),p*p)
    assert f == red(r.add(z(6),s.peval(specialize(u),g),p**4),p**8)
    J = r.Frame(s.central_jet(F,x,p),32)
    assert J.rank == 27
    assert (J.solve(r.negative(carry)) is not None) == (kind == "positive")
    if kind == "row28 negative":
        assert r.digest(red(x,p**7)) == (
            "598c6dd21cbf001dc410553048211405cd27b913ea1769bfd4502df671ac8e99")
    print(kind,x,[(i,c) for i,c in enumerate(carry) if c],r.digest(x))

ledger, controls = [], set()
for u in range(p):
    P = specialize(u)
    Q = {a:red(c) for a,c in P.items() if any(red(c))}
    H2 = {a:red(c,p*p) for a,c in P.items() if sum(a) == 2}
    W, bb = quotient(Q,5,6)
    assert W.rank == 2 and len(bb) == 11
    stats, veto, details = Counter(), Counter(), []
    n6 = n7 = n8 = 0
    for b in bb:
        J = r.Frame(list(zip(*s.derivative(Q,b))),5)
        T = {a:r.matvec(J.left,r.divide(c,p))
             for a,c in s.restrict(P,b,W.right).items()}
        V, ww = quotient(T,len(W.right),len(J.left))
        n6 += len(ww)*p**(len(V.right)+15-J.rank)
        if J.rank:
            assert J.rank == 1 and V.rank == 1 and len(ww) == 2
            directions = [r.lin(W.right,v,5) for v in V.right]
            for w0 in ww:
                h = r.shift(b,W.right,w0)

                def c29(l):
                    return s.peval(P,r.shift(h,directions,l))[i29]//p**2 % p

                c = c29(z(2))
                assert c and all(c29(l) == c for l in r.indices(2,3))
            continue

        assert V.rank == 2 and len(ww) == 11
        for w0 in ww:
            for v in product(range(p),repeat=len(V.right)):
                h = r.shift(b,W.right,r.shift(w0,V.right,v))
                B = H2.copy()
                B[z(5)] = r.divide(red(s.peval(P,h),p**4),p*p)
                for j, c in enumerate(s.derivative(P,h)):
                    B[r.unit(5,j)] = r.divide(red(c,p**3),p)
                B0 = {a:red(c) for a,c in B.items() if any(red(c))}
                D, tt = quotient(B0,5,6)
                n7 += len(tt)*p**(len(D.right)+15)
                for t in tt:
                    L = r.Frame(list(zip(*s.derivative(B0,t))),5)
                    C = {a:r.matvec(L.left,r.divide(c,p))
                         for a,c in s.restrict(B,t,D.right).items()}
                    if D.rank == 3:
                        left = list(map(tuple,L.left))
                        assert L.rank == 2 and r.unit(6,i28) in left
                        i = left.index(r.unit(6,i28))
                        c = C[z(len(D.right))][i]
                        assert c and all(not any(red(v)) for a,v in C.items() if any(a))
                        assert red(C[z(len(D.right))]) == tuple(
                            c if j == i else 0 for j in range(len(left)))
                        veto[c] += 1
                        stats[3,2,0,0] += 1
                        details.append((h,t,3,2,c))
                        if u == 0 and "row28 negative" not in controls:
                            check(u,h,t,z(5),"row28 negative")
                            controls.add("row28 negative")
                        continue

                    assert D.rank == 2
                    E, ee = quotient(C,len(D.right),len(L.left))
                    stats[2,L.rank,E.rank,len(ee)] += 1
                    n8 += len(ee)*p**(len(E.right)+20-L.rank)
                    details.append((h,t,2,L.rank,E.rank,len(ee)))
                    if u == 0 and L.rank == 1 and ee and "positive" not in controls:
                        w = r.shift(t,D.right,ee[0])
                        rhs = r.negative(r.divide(red(s.peval(B,w),p*p),p))
                        eta = L.solve(rhs)
                        assert eta is not None
                        check(u,h,w,eta,"positive")
                        check(u,h,w,r.add(eta,r.unit(5,L.pivots[0])),"matched negative")
                        controls.add("positive")

    assert stats == {(3,2,0,0):2420,(2,1,1,2):110,(2,0,2,11):11}
    assert veto == {i:242 for i in range(1,p)}
    assert (n6,n7,n8) == (31*p**16,31*p**19,31*p**22)
    X = red(r.shift(y,S.right,A(u),p),p*p)
    assert raw(u,z(5),2)[1] == X
    ledger.append((u,X,n6,n7,n8,details))

assert len({row[1] for row in ledger}) == 11
assert controls == {"positive","row28 negative"}
print("nodes",nodes)
print("counts",Counter(row[2:5] for row in ledger))
print("digest",r.digest(ledger))
