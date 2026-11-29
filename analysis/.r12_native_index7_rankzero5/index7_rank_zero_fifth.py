from itertools import product
from math import comb, factorial
from hashlib import sha256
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

assert tuple(k) == (1740, 1722, 1688, 1362)
cat = json.loads((path / "final_cpp_canonical.json").read_bytes())
seed = tuple(t for row in cat[7][0] for t in row[1:])
assert seed == (0,1,4,6,1,5,0,0,5,8,8,9,8,4,0,0,
                3,7,1,10,10,9,0,0,5,2,10,9,6,3,0,0)

def F(x, mod):
    blocks = [[k[i]] + list(x[8*i:8*i+8]) for i in range(4)]
    return tuple(residual(blocks, mod, twist=1)) + ((x[1]-1) % mod,)

def red(x, mod=p):
    return tuple(t % mod for t in x)

def forward(x, depth):
    mod = p**depth
    f = F(x, p*mod)
    assert not any(red(f, mod))
    cols = []
    for j in range(32):
        fj = F(r.add(x, r.unit(32, j), mod), p*mod)
        cols.append(r.divide(red(r.add(fj, f, -1), p*mod), mod))
    return cols, r.divide(f, mod)

cols, c = forward(seed, 1)
J0 = list(zip(*cols))
K = r.Frame(J0, 32)
step = K.solve(r.negative(c))
assert K.rank == 27 and step is not None
y = red(r.add(seed, step, p), p*p)
assert not any(F(y, p*p))

rows = r.Frame(cols, 33).pivots
free = [i for i in range(32) if i not in K.pivots]
out = [i for i in range(33) if i not in rows]
U = r.Frame([[J0[i][j] for j in K.pivots] for i in rows], 27)
assert U.rank == 27 and free == [27,28,29,30,31]
assert out == [14,15,28,29,30,31]

def parent(a):
    return red(r.shift(y, K.right, a, p), p*p)

def graph(a, level):
    x = list(y)
    for j, t in zip(free, a):
        x[j] = (y[j] + p*t) % p**level
    for j in range(1, level):
        mod = p**j
        f = F(x, p*mod)
        step = U.solve(r.negative(r.divide(tuple(f[i] for i in rows), mod)))
        for i, t in zip(K.pivots, step):
            x[i] = (x[i] + mod*t) % p**level
    f = F(x, p**level)
    assert all(not f[i] for i in rows)
    assert red(x, p*p) == parent(a)
    return tuple(f[i] for i in out), tuple(x)

D = [(10,1,0,0,0), (0,0,9,1,0), (3,0,5,0,1)]

def aparam(m, s):
    return r.shift((0,0,7,0,0), D, (m+5+2*s, s, 2*m))

def embed(m, s, h):
    return r.add(aparam(m, s), h, p)

def nodes(weights):
    return [a for a in r.indices(len(weights), 4) if r.dot(a, weights) <= 4]

def packet(data):
    # Convert the lower-set Newton interpolant to monomial coefficients.
    d = len(next(iter(data)))
    z = (0,)*6
    coeff = {}
    falling = [(1,)]
    for i in range(4):
        w = [0]*(i+2)
        for j, v in enumerate(falling[-1]):
            w[j] -= i*v
            w[j+1] += v
        falling.append(tuple(w))
    for a in data:
        box = list(product(*(range(e+1) for e in a)))
        c = z
        unit = 1
        for e in a:
            unit *= factorial(e)
        for b in box:
            w = (-1)**(sum(a)-sum(b))
            for e, j in zip(a, b):
                w *= comb(e, j)
            c = r.add(c, data[b], w)
        c = red(r.add(z, c, pow(unit, -1, p)))
        if not any(c):
            continue
        for b in box:
            w = 1
            for e, j in zip(a, b):
                w *= falling[e][j]
            coeff[b] = red(r.add(coeff.get(b, z), c, w))
    return {a: c for a, c in coeff.items() if any(c)}

def evaluate(poly, x):
    out = (0,)*6
    for a, c in poly.items():
        w = 1
        for t, e in zip(x, a):
            w = w*pow(t, e, p) % p
        out = r.add(out, c, w)
    return red(out)

big = nodes((1,1,2,2,2,2,2))
assert len(big) == 60
data = {v: r.divide(graph(embed(v[0], v[1], v[2:]), 5)[0], p**4)
        for v in big}
H = packet(data)
for v in big:
    m = v[0]
    assert evaluate(H, v)[2:] == (2*m*(m-7)**3 % p, 0, 0, 0)
assert [m for m in range(p) if 2*m*(m-7)**3 % p == 0] == [0,7]

def expected(m, s, h):
    a, b, c, d, f = h
    u = a+b-3*f
    ell = c+2*d-5*f-3*u
    if m == 0:
        e = ell-(4+3*s+s*s)
        t = b-2*d-6*f
        g = 3*e*e+(3*u+1+4*s+10*s*s)*e+10*u+7*t+1+4*s+6*s*s
    else:
        e = ell-(6+7*s+s*s)
        g = e*(3*e+3*u+5+3*s+10*s*s)
    return red((g, 8*e*e, 0, 0, 0, 0))

small = nodes((1,2,2,2,2,2))
assert len(small) == 35
for m in (0,7):
    for s, *h in small:
        assert evaluate(H, (m,s,*h)) == expected(m,s,h)
    for s in range(p):
        specialized = {}
        for a, c in H.items():
            b = a[2:]
            specialized[b] = red(r.add(specialized.get(b, (0,)*6),
                                        c, m**a[0]*s**a[1]))
        W = r.constant_translation(specialized, 5, 6)
        assert W.right == ([(9,2,9,1,0),(8,6,5,0,1)] if m == 0 else D)

def original_digit(x):
    cols, carry = forward(x, 4)
    J = r.Frame(list(zip(*cols)), 32)
    assert J.rank == 27
    return J, carry

old = (14333,1,12456,3526,9417,8475,11671,12441,
       13304,7488,1328,4794,14011,4514,5225,3927,
       4205,9687,7723,1033,670,9964,11374,1848,
       10972,11178,4344,42,6,135,0,11)
assert red(old, p*p) == parent(aparam(6,0))
J, carry = original_digit(old)
assert carry[28] == 10 and J.solve(r.negative(carry)) is None

def control(m, s, h, live):
    f, rep = graph(embed(m,s,h), 5)
    assert red(r.divide(f,p**4)) == evaluate(H,(m,s,*h))
    x4 = red(rep, p**4)
    J, carry = original_digit(x4)
    step = J.solve(r.negative(carry))
    assert (step is not None) == live
    x = rep
    if live:
        x = red(r.add(x4, step, p**4), p**5)
        assert not any(F(x,p**5))
    print("control", m, s, h, live, r.divide(f,p**4), x, r.digest(x))
    return red(x,p*p)

h0 = (-3,3,4,0,0)
control(0,0,h0,True)
u = control(0,1,h0,False)
v = control(0,1,(0,0,8,0,0),True)
assert u == v == parent(aparam(0,1))
assert control(0,1,(10,1,8,0,0),False) == v
control(7,0,(0,0,6,0,0),True)
for m,s,h in ((0,1,(0,0,8,0,0)), (7,0,(0,0,6,0,0))):
    f,x = graph(embed(m,s,h),5)
    g,w = graph(embed(m,s,r.add(h,(1,2,3,4,5),p)),5)
    assert not any(f+g) and x != w and red(x,p**3) == red(w,p**3)

parents = {parent(aparam(m,s)) for m in range(p) for s in range(p)}
assert len(parents) == 121
print("counts", len(parents), p**10, 99, 11, p**13, 11, p**14, p**14+p**15)
print("jet digest", r.digest(sorted(H.items())))
