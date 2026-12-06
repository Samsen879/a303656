from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb, prod
from pathlib import Path
import json
import sys

root = Path(sys.argv[1])
def checked(name, digest):
    data = (root / name).read_bytes()
    assert sha256(data).hexdigest() == digest
    return data

ns = {"__name__": "frozen"}
exec(checked("ramified.py",
    "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40"), ns)
catalog = json.loads(checked("final_cpp_canonical.json",
    "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"))
p, residual, constants = (ns[k] for k in ("p", "residual", "k"))
assert p == 11
seed = tuple(x for row in catalog[1][0] for x in row[1:])
assert seed[:3] == (0, 0, 1)

def F(x, m):
    blocks = [[constants[i], *x[8*i:8*i+8]] for i in range(4)]
    return tuple(residual(blocks, m, twist=1)) + ((x[2]-1) % m,)

def unit(n, j):
    return tuple(int(i == j) for i in range(n))

def add(a, b, c):
    return tuple(x+c*y for x, y in zip(a, b))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def quo(v, q):
    assert all(x % q == 0 for x in v)
    return tuple(x//q for x in v)

def frame(A):
    m, n = len(A), len(A[0])
    R = [list(row) + [int(i == j) for j in range(m)]
         for i, row in enumerate(A)]
    pivots = []
    for j in range(n):
        i = len(pivots)
        t = next((t for t in range(i, m) if R[t][j] % p), None)
        if t is None:
            continue
        R[i], R[t] = R[t], R[i]
        a = pow(R[i][j], -1, p)
        R[i] = [a*x % p for x in R[i]]
        for t, row in enumerate(R):
            if t != i and row[j] % p:
                R[t] = [(x-row[j]*y) % p for x, y in zip(row, R[i])]
        pivots.append(j)
    def solve(b):
        c = [dot(row[n:], b) % p for row in R]
        if any(c[len(pivots):]):
            return None
        z = [0]*n
        for j, a in zip(pivots, c):
            z[j] = a
        return z
    return pivots, solve

def digit(x, level):
    q = p**level
    f = F(x, p*q)
    cols = [quo(tuple((b-a) % (p*q) for a, b in
                      zip(f, F(add(x, unit(32, j), q), p*q))), q)
            for j in range(32)]
    return cols, quo(f, q)

cols, _ = digit(seed, 1)
J = list(zip(*cols))
pivots, _ = frame(J)
rows, _ = frame(cols)
free = [j for j in range(32) if j not in pivots]
out = [i for i in range(33) if i not in rows]
assert free == [27,28,29,30,31] and out == [14,15,28,29,30,31]
minor, regular = frame([[J[i][j] for j in pivots] for i in rows])
assert len(minor) == 27

def graph(h, level):
    x = list(seed)
    for j, t in zip(free, h):
        x[j] = t % p**level
    for d in range(1, level):
        q = p**d
        f = F(x, p*q)
        step = regular(quo(tuple(-f[i] for i in rows), q))
        for j, b in zip(pivots, step):
            x[j] = (x[j]+q*b) % p**level
    f = F(x, p**level)
    assert all(f[i] == 0 for i in rows)
    return tuple(f[i] for i in out), tuple(x)

h2 = (114,0,41,33,44)
h3 = add(h2, (0,2,3,8,6), p**2)
d, e = (5,10,1,0,3), (7,4,0,1,0)
K, W = (2,7,1,0,0), (1,1,0,0,1)
assert graph(h2, 2)[1] == (
    110,66,1,77,35,17,66,33,85,70,78,29,107,57,22,11,
    62,59,49,105,45,102,33,77,26,62,35,114,0,41,33,44)

@lru_cache(None)
def packet(a, b, u):
    h = add(add(add(h3, d, p**2*a), e, p**2*b), u, p**3)
    f, x = graph(h, 8)
    return quo(f[:2], p**6) + quo(f[2:], p**7), x

weights = (2,2,3,3,3,3,3)
nodes = sorted((j for j in product(range(4), range(4), *(range(3),)*5)
                if dot(j, weights) <= 7), key=sum)
assert len(nodes) == 55
newton = {}
def lead(a, b, u):
    j = (a % p, b % p, *(x % p for x in u))
    result = [0, 0]
    for i, c in newton.items():
        k = prod(comb(x, y) for x, y in zip(j, i))
        result = [x+k*y for x, y in zip(result, c)]
    return tuple(x % p for x in result)

for a, b, *u in nodes:
    f, _ = packet(a, b, tuple(u))
    assert f[2:] == (10*(a-5)**3 % p, 0, 0, 0)
    newton[(a,b,*u)] = tuple((x-y) % p for x, y in zip(f, lead(a,b,u)))

for a, b, *u in nodes:
    x, y, r, s, t = u
    H, B = lead(a, b, (x-2*r-7*s-t, y-7*r-4*s-t, 0, 0, 0))
    assert lead(a,b,u) == ((H+(a-5)*(r-4*t)) % p, B)

def quadratic(f, n, m):
    C = f((0,)*n)
    E = [unit(n, j) for j in range(n)]
    U = [f(e) for e in E]
    diag = [tuple((a-2*b+c)*pow(2,-1,m) % m
                  for a,b,c in zip(f(add(e,e,1)), v, C))
            for e,v in zip(E,U)]
    L = [tuple((a-b-c) % m for a,b,c in zip(v,d,C))
         for v,d in zip(U,diag)]
    Q = {(i,j): tuple((a-b-c+d) % m for a,b,c,d in
                      zip(f(add(E[i],E[j],1)), U[i], U[j], C))
         for i in range(n) for j in range(i)}
    Q.update({(i,i): v for i,v in enumerate(diag)})
    def value(u):
        return tuple((C[k]+sum(x*l[k] for x,l in zip(u,L))+
                      sum(u[i]*u[j]*q[k] for (i,j),q in Q.items())) % m
                     for k in range(len(C)))
    def columns(u):
        return [tuple((L[i][k]+sum(u[j]*Q[max(i,j),min(i,j)][k]*
                                    (1+(i==j)) for j in range(n))) % m
                      for k in range(len(C))) for i in range(n)]
    return value, columns, C, L, Q

pos = neg = outside = None
for b in range(p):
    for a in range(p):
        pairs = [(X,Y) for X,Y in product(range(p),repeat=2)
                 if lead(a,b,(X,Y,0,0,0))[1] == 0]
        if a != 5:
            assert len(pairs) == 22
            if (a,b) == (1,0):
                X, Y = pairs[0]
                u = (X,Y,0,0,0)
                H, _ = lead(a,b,u)
                _, outside = packet(a,b,add(u,K,-H*pow(a-5,-1,p) % p))
                assert not any(F(outside,p**7))
                assert F(outside,p**8)[28] == 9*p**7
            continue

        assert pairs == [(X,(2*X+9-b) % p) for X in range(p)]
        val, deriv, *_ = quadratic(lambda u:packet(a,b,u)[0][:2],5,p**2)
        hist = Counter()
        for X,Y in pairs:
            u0 = (X,Y,0,0,0)
            A = deriv(u0)
            piv, solve = frame(list(zip(*A)))
            rank = len(piv)
            assert rank == (Y != 10)
            def carry(z):
                u = add(add(add(u0,K,z[0]),e,z[1]),W,z[2])
                return quo(val(u),p)
            cv, _, C, L, Q = quadratic(carry,3,p)
            if rank:
                v = next((x % p,y % p) for x,y in A if x % p or y % p)
                def project(w):
                    return (v[0]*w[1]-v[1]*w[0]) % p
                q = project(Q[0,0])
                assert q and project(Q[2,0]) == 3*q % p
                assert project(Q[2,2]) == 5*q % p
                assert project(L[2]) == 7*project(L[0]) % p
                assert project(L[1]) == 0
                assert all(project(c)==0 for ij,c in Q.items() if 1 in ij)
                assert sum((q*z*z+project(L[0])*z+project(C)) % p == 0
                           for z in range(p)) == 2
            else:
                assert L[1] == (0,0)
                assert all(c==(0,0) for ij,c in Q.items() if 1 in ij)

            good = 0
            for r,t in product(range(p),repeat=2):
                fix = solve([-x for x in cv((r,0,t))])
                good += fix is not None
                if (b,X) == (0,1):
                    u = add(add(u0,K,r),W,t)
                    if fix is not None and pos is None:
                        ug = add(u,fix,p)
                        assert ug == (118,7,0,0,7)
                        _, pos = packet(5,0,ug)
                        assert not any(F(pos,p**8))
                    if fix is None and neg is None:
                        assert u == (1,0,0,0,0)
                        rr, neg = packet(5,0,u)
                        assert rr == (66,33,0,0,0,0)
                        assert not any(F(neg,p**7))
                        jac, rhs = digit(neg,7)
                        assert frame(list(zip(*jac)))[1]([-x for x in rhs]) is None
            assert good == (2*p if rank else p)
            hist[rank] += 1
        assert hist == Counter({1:10,0:1})

def red(x, level):
    return tuple(v % p**level for v in x)

assert red(pos,3) == red(neg,3) != red(outside,3)
assert all(red(x,2) == graph(h2,2)[1] for x in (pos,neg,outside))
print("weighted nodes",len(nodes))
print("live parent",red(pos,3))
print("original eighth root",pos)
print("nonliftable seventh root",red(neg,7))
print("per-parent counts",p**15,22*p**17,p**19,31*p**21)

