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
red = lambda v, m=p: tuple(x % m for x in v)
path = Path(sys.argv[1])
for name, digest in r.INPUT_HASHES.items():
    assert sha256((path / name).read_bytes()).hexdigest() == digest

sys.path.insert(0, str(path))
from ramified import residual, k

assert tuple(k) == (1740, 1722, 1688, 1362)
cat = json.loads((path / "final_cpp_canonical.json").read_bytes())
x0 = tuple(x for row in cat[1][0] for x in row[1:])
assert next(i for i, x in enumerate(x0) if x) == 2 and x0[2] == 1

def F(x, m):
    rows = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(rows, m, twist=1)) + ((x[2]-1) % m,)

S, y = r.initial_chart(F, x0)
J = s.central_jet(F, x0, p)
cols = S.pivots
rows = r.Frame(list(zip(*J)), 33).pivots
free = [i for i in range(32) if i not in cols]
rest = [i for i in range(33) if i not in rows]
U = r.Frame([[J[i][j] for j in cols] for i in rows], len(cols))
assert U.rank == 27
assert free == [27,28,29,30,31] and rest == [14,15,28,29,30,31]

def raw(a, level):
    x = list(y)
    for j, t in zip(free, a):
        x[j] = (y[j] + p*t) % p**level
    for digit in range(1, level):
        m = p**digit
        f = F(x, p*m)
        step = U.solve(r.negative(r.divide(tuple(f[i] for i in rows), m)))
        for j, t in zip(cols, step):
            x[j] = (x[j] + m*t) % p**level
    f = F(x, p**level)
    assert all(not f[i] for i in rows)
    return tuple(f[i] for i in rest), tuple(x)

def packet(fun, weights, cut, modulus):
    dim = len(weights)
    nodes = [a for a in r.indices(dim, cut) if r.dot(a, weights) <= cut]
    vals = {a: fun(a) for a in nodes}
    width = len(vals[z(dim)])
    falling = [(1,)]
    for i in range(cut):
        coeff = [0]*(i+2)
        for j, t in enumerate(falling[-1]):
            coeff[j] -= i*t
            coeff[j+1] += t
        falling.append(tuple(coeff))
    coefficients = {}
    for a in nodes:
        delta = z(width)
        for b in product(*(range(t+1) for t in a)):
            weight = (-1)**(sum(a)-sum(b))
            for x, y in zip(a, b):
                weight *= comb(x, y)
            delta = r.add(delta, vals[b], weight)
        unit = 1
        for t in a:
            unit = unit*factorial(t) % modulus
        delta = red(r.add(z(width), delta, pow(unit, -1, modulus)), modulus)
        if not any(delta):
            continue
        for b in product(*(range(t+1) for t in a)):
            weight = 1
            for t, j in zip(a, b):
                weight = weight*falling[t][j] % modulus
            if weight:
                coefficients[b] = red(
                    r.add(coefficients.get(b, z(width)), delta, weight), modulus)
    return {a: c for a, c in coefficients.items() if any(c) or a == z(dim)}, len(nodes)

G, n = packet(lambda a: r.divide(raw(a, 4)[0], p*p), (1,)*5, 3, p*p)
assert n == 56
assert all(not any(red(c)) for a, c in G.items() if sum(a) == 3)
P = {a: red(c) for a, c in G.items()}

def derivative(a):
    return tuple(t % p for col in s.derivative(P, a) for t in col)

B = derivative(z(5))
J0 = r.Frame(list(zip(*(r.add(derivative(r.unit(5,j)), B, -1)
                        for j in range(5)))), 5)
c, L = J0.solve(r.negative(B)), J0.right
assert J0.rank == 2 and c == (1,7,0,0,0)
assert L == [(2,7,1,0,0), (7,4,0,1,0), (1,1,0,0,1)]

def prior(w):
    return r.divide(red(s.peval(G, r.shift(c, L, w)), p*p), p)

Q, _ = r.interpolate(prior, 3, 3)
for w in r.indices(3, 3):
    assert s.peval(Q, w)[rest.index(15)] % p == 9*(w[2]-3*w[0]-6)**2 % p
for x, v in r.indices(2, 3):
    assert not any(red(s.peval(Q, (x,v,6+3*x))))

a0, d, e = (0,0,6,1,2), (0,1,3,1,9), (1,0,3,9,9)
assert {red(r.shift(c,L,(u,v,6+3*u))) for u,v in product(range(p),repeat=2)} == {
    red(r.shift(a0,(d,e),w)) for w in product(range(p),repeat=2)}

def parent(u, v):
    return red(r.shift(y, S.right, r.shift(a0, (d,e), (u,v)), p), p*p)

def point(u, v, h):
    return tuple(r.add(r.shift(a0, (d,e), (u,v)), h, p))

H, n = packet(lambda w: r.divide(raw(point(*w[:2], w[2:]), 6)[0], p**4),
              (1,1,2,2,2,2,2), 5, p*p)
assert n == 116
j28 = rest.index(28)
assert all(not c[j28] % p for a, c in H.items() if any(a[2:]))
for u, v in r.indices(2, 5):
    assert s.peval(H, (u,v,*z(5)))[j28] % p == 8*(u+v-1)*(u+v+1)**3 % p

def specialize(u, v):
    P = {}
    for a, c in H.items():
        b = a[2:]
        P[b] = red(r.add(P.get(b, z(6)), c, u**a[0]*v**a[1]), p*p)
    return P

def quotient(Q, dim, width):
    W = r.constant_translation(Q, dim, width)
    return W, list(r.axis_roots(Q, width, dim, W.pivots))

def witness(s0, u, h, kind):
    X = parent(u, s0-u)
    f, x = raw(point(u, s0-u, h), 6)
    assert red(x, p*p) == X and not any(F(x, p**5))
    assert (not any(F(x, p**6))) == (kind == "positive")
    J = r.Frame(s.central_jet(F, x, p), 32)
    rhs = r.negative(r.divide(F(x, p**6), p**5))
    assert J.rank == 27
    assert (J.solve(rhs) is not None) == (kind == "positive")
    print(kind, X, x, r.divide(f, p**5), r.digest(x))

samples, ledger = set(), []
for s0 in range(p):
    for u in range(p):
        v = s0-u
        X = parent(u, v)
        P = specialize(u, v)
        Q = {a: red(c) for a, c in P.items() if any(red(c))}
        n5 = n6 = 0
        data = []
        if s0 not in (1,p-1):
            assert 8*(s0-1)*(s0+1)**3 % p
        else:
            W, roots = quotient(Q, 5, 6)
            assert len(roots) == p and W.rank == (3 if s0 == 1 else 2)
            n5 = len(roots)*p**(len(W.right)+10)
            stats = Counter()
            for b in roots:
                J = r.Frame(list(zip(*s.derivative(Q, b))), 5)
                T = {a: r.matvec(J.left, r.divide(c,p))
                     for a,c in s.restrict(P,b,W.right).items()}
                V, rr = quotient(T, len(W.right), len(J.left))
                n6 += len(rr)*p**(len(V.right)+15-J.rank)
                stats[J.rank,V.rank,len(rr)] += 1
                data.append((b,J.rank,V.rank,len(rr)))
                if s0 == 1 and u == 0 and "failed line" not in samples:
                    witness(s0,u,b,"failed line")
                    samples.add("failed line")
                if s0 == p-1 and u == 0 and J.rank == 1 and "positive" not in samples:
                    h = r.shift(b,W.right,rr[0])
                    rhs = r.negative(r.divide(red(s.peval(P,h),p*p),p))
                    t = J.solve(rhs)
                    assert t is not None
                    h = r.add(h,t,p)
                    witness(s0,u,h,"positive")
                    witness(s0,u,r.add(h,r.unit(5,J.pivots[0]),p),"matched negative")
                    samples.add("positive")
            if s0 == 1:
                assert stats == {(1,1,0):11} and n5 == p**13 and n6 == 0
            else:
                assert stats == {(1,1,2):10,(0,2,11):1}
                assert n5 == p**14 and n6 == 31*p**16
        ledger.append((s0,u,X,p**10,n5,n6,data))

assert len({row[2] for row in ledger}) == p*p
print("rank-zero plane", parent(0,0),
      red(r.lin(S.right,d,32)), red(r.lin(S.right,e,32)))
print("counts", Counter((row[3],row[4],row[5]) for row in ledger))
print("digest", r.digest(ledger))
