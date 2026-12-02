import argparse
import ctypes
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import comb
from pathlib import Path
from random import Random
import sys

p = 11
p2, p3, p4, p5 = (p**i for i in range(2, 6))
MODS = (p2, p3, p4, p5)
INPUT_HASHES = {
    "ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "final_cpp_canonical.json": "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}
# Compatible mod p^2 for p^3, compatible for p^4, positive for p^5, total,
# SHA-256 of canonical parents, SHA-256 of all [parent, rank, count] records.
EXPECTED = {
    1: (14641, 231, 132, 142*p**13,
        "56833b1d3e7eaadd21c33ad6ba1cebb4a1a6d1cc33cd01ffa3c26b1b5cf26c8a",
        "94c5ca03a24f10daf399e043dba0d8f9aa68fbe0661d19d8cfd607182692bda1"),
    22: (29161, 462, 264, 284*p**15,
         "088494fd251713d8359e4b54fb5ff43d315a94426d24c2d268829a36218521a1",
         "48195d6b51d3ca439878bccf78201159bc4d523043f4e463d86bd3107f4e9f20"),
    76: (1771561, 3761, 1332, p**22+10*p**20+p**18,
         "41a1a03d9a9c7c8d72154b88d84ef2b76bbb920c457e4374efca3037a420c05c",
         "a792618eb62bad25de1d7991048255c4b4fe037d3cd9c8442bdbfcc880485b8b"),
}

def packed(value):
    return json.dumps(value, separators=(",", ":")) + "\n"

def digest(value):
    return sha256(packed(value).encode("ascii")).hexdigest()

def unit(n, j):
    return tuple(int(i == j) for i in range(n))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def matvec(A, b):
    return tuple(dot(row, b) % p for row in A)

def add(a, b, scale=1):
    return tuple(x + scale*y for x, y in zip(a, b))

def negative(x):
    return tuple(-t for t in x)

def lin(cols, v, n):
    return tuple(dot(v, row) for row in zip(*cols)) if cols else (0,)*n

def shift(x, cols, v, scale=1):
    return add(x, lin(cols, v, len(x)), scale)

def divide(v, q):
    assert all(x % q == 0 for x in v)
    return tuple(x//q for x in v)

class Frame:
    """Row reduction, retaining row operations and both nullspaces."""
    def __init__(self, A, n):
        m = len(A)
        aug = [list(row) + list(unit(m, j)) for j, row in enumerate(A)]
        pivots = []
        for col in range(n):
            top = len(pivots)
            i = next((i for i in range(top, m) if aug[i][col] % p), None)
            if i is None:
                continue
            aug[top], aug[i] = aug[i], aug[top]
            inv = pow(aug[top][col], -1, p)
            aug[top] = [inv*x % p for x in aug[top]]
            for i, row in enumerate(aug):
                if i != top and row[col] % p:
                    aug[i] = [(x-row[col]*y) % p for x, y in zip(row, aug[top])]
            pivots.append(col)
        self.pivots, self.rank, self.n = pivots, len(pivots), n
        self.ops = tuple(row[n:] for row in aug[:self.rank])
        self.left = tuple(row[n:] for row in aug[self.rank:])
        self.right = []
        for j in range(n):
            if j not in pivots:
                vec = list(unit(n, j))
                for row, i in zip(aug, pivots):
                    vec[i] = -row[j] % p
                self.right.append(tuple(vec))
        assert all(not any(matvec(A, v)) for v in self.right)
        assert all(not any(matvec(zip(*A), w)) for w in self.left)

    def solve(self, b):
        if any(matvec(self.left, b)):
            return None
        x = [0]*self.n
        for i, t in zip(self.pivots, matvec(self.ops, b)):
            x[i] = t
        return tuple(x)

@lru_cache(None)
def indices(d, s):
    if d == 0:
        return ((),)
    return tuple((i,)+a for i in range(s+1) for a in indices(d-1, s-i))

@lru_cache(None)
def binomial_poly(j):
    coeff = [1]
    for i in range(j):
        out = [0]*(len(coeff)+1)
        for t, c in enumerate(coeff):
            out[t] -= i*c
            out[t+1] += c
        inv = pow(i+1, -1, p)
        coeff = [c*inv % p for c in out]
    return coeff

@lru_cache(None)
def newton_plan(d, s):
    plan = []
    for a in indices(d, s):
        diffs, terms = [], []
        for b in product(*(range(i+1) for i in a)):
            u, v = (-1)**(sum(a)-sum(b)), 1
            for i, j in zip(a, b):
                u *= comb(i, j)
                v *= binomial_poly(i)[j]
            diffs.append((b, u))
            if v % p:
                terms.append((b, v % p))
        plan.append((diffs, terms))
    return plan

def interpolate(fun, d, s):
    values = {a: fun(a) for a in indices(d, s)}
    m = len(values[(0,)*d])
    out = {}
    for diffs, terms in newton_plan(d, s):
        c = [sum(v*values[b][i] for b, v in diffs) % p for i in range(m)]
        if any(c):
            for b, mult in terms:
                out[b] = [(x+mult*y) % p for x, y in zip(out.get(b, [0]*m), c)]
    return {b: c for b, c in out.items() if any(c)}, m

def constant_translation(poly, d, m, degrees_from=1):
    # For the quadratic radical, retain only the derivative of the quadratic part.
    equations = {}
    for a, values in poly.items():
        if sum(a) < degrees_from:
            continue
        for j, exponent in enumerate(a):
            if exponent:
                b = a[:j] + (exponent-1,) + a[j+1:]
                rows = equations.setdefault(b, [[0]*d for _ in range(m)])
                for i, c in enumerate(values):
                    rows[i][j] = exponent*c % p
    return Frame([row for block in equations.values() for row in block], d)

def jacobian(poly, x, m):
    d = len(x)
    rows = [[0]*d for _ in range(m)]
    for a, values in poly.items():
        for j, exponent in enumerate(a):
            if exponent:
                mult = exponent
                for i, t in enumerate(x):
                    mult = mult*pow(t, a[i]-(i == j), p) % p
                for i, c in enumerate(values):
                    rows[i][j] = (rows[i][j]+mult*c) % p
    return rows

def axis_roots(poly, m, d, axes):
    """Keep the complementary coordinates and set all other coordinates to zero."""
    axes = tuple(axes)
    terms = [[] for _ in range(m)]
    for a, values in poly.items():
        support = [(j, e) for j, e in enumerate(a) if e]
        if all(j in axes for j, e in support):
            for i, c in enumerate(values):
                if c:
                    terms[i].append((support, c))
    x = [0]*d
    for v in product(range(p), repeat=len(axes)):
        for j, t in zip(axes, v):
            x[j] = t
        for row in terms:
            value = 0
            for support, c in row:
                for j, e in support:
                    c *= x[j]**e
                value += c
            if value % p:
                break
        else:
            yield tuple(x)

def initial_chart(F, x):
    b = F(x, p2)
    cols = [divide(add(F(add(x, unit(32, j), p), p2), b, -1), p)
            for j in range(32)]
    R = Frame(list(zip(*cols)), 32)
    v = R.solve(negative(divide(b, p)))
    assert v is not None
    return R, add(x, v, p)

def canonical_parents(F, R, x1):
    K, W = R.right, R.left
    d = len(K)
    def quad(t):
        return matvec(W, divide(F(shift(x1, K, t, p), p3), p2))
    poly, m = interpolate(quad, d, 2)
    T = constant_translation(poly, d, m)
    found, n3 = [], 0
    for t0 in axis_roots(poly, m, d, T.pivots):
        assert not any(quad(t0))
        e = len(T.right)
        n3 += p**e
        M = Frame(jacobian(poly, t0, m), d)
        def cubic(s):
            X = shift(x1, K, shift(t0, T.right, s), p)
            v = R.solve(negative(divide(F(X, p3), p2)))
            assert v is not None
            Y = add(X, v, p2)
            return matvec(M.left, matvec(W, divide(F(Y, p4), p3)))
        c, ell = interpolate(cubic, e, 3)
        U = constant_translation(c, e, ell)
        for s0 in axis_roots(c, ell, e, U.pivots):
            assert not any(cubic(s0))
            for w in product(range(p), repeat=len(U.right)):
                s = shift(s0, U.right, w)
                X = shift(x1, K, shift(t0, T.right, s), p)
                found.append(tuple(x % p2 for x in X))
    assert len(found) == len(set(found))
    return n3, sorted(found)

def fifth_count(F, R, X):
    K, W = R.right, R.left
    k = len(K)
    v = R.solve(negative(divide(F(X, p3), p2)))
    assert v is not None
    Y = add(X, v, p2)
    b = divide(F(Y, p4), p3)
    B = [add(divide(F(add(Y, col, p2), p4), p3), b, -1) for col in K]
    M = Frame(list(zip(*(matvec(W, col) for col in B))), k)
    u = M.solve(negative(matvec(W, b)))
    assert u is not None
    V = shift(Y, K, u, p2)
    w = R.solve(negative(divide(F(V, p4), p3)))
    assert w is not None
    Z = add(V, w, p3)
    assert not any(F(Z, p4))
    D = []
    for t in M.right:
        w = R.solve(negative(lin(B, t, 33)))
        assert w is not None
        D.append(add(tuple(p2*x for x in lin(K, t, 32)), w, p3))

    def gate(s):
        carry = divide(F(shift(Z, D, s), p5), p4)
        return matvec(M.left, matvec(W, carry))

    d = len(D)
    poly, m = interpolate(gate, d, 2)
    T = constant_translation(poly, d, m, degrees_from=2)
    linear = jacobian(poly, (0,)*d, m)
    C = Frame([tuple(dot(row, v) % p for v in T.right)
               for row in linear], len(T.right))
    proj = {a: matvec(C.left, c) for a, c in poly.items()}
    n = sum(1 for _ in axis_roots(proj, len(C.left), d, T.pivots))
    return M.rank, n*p**(len(T.right)-C.rank+2*k-M.rank)

def evaluator(native, original, constants, x0):
    g = next(j for j, t in enumerate(x0) if t)
    gv = x0[g]
    args = {q: (pow(-22560, -1, q), pow(1218, -1, q)) for q in MODS}
    integer = ctypes.c_longlong
    buf = (integer*33)()

    def F(x, q):
        native((integer*32)(*x), q, *args[q], g, gv, buf)
        return tuple(buf)

    rng = Random(1299)
    for q in MODS:
        for _ in range(4):
            x = [rng.randrange(-q, 2*q) for i in range(32)]
            rows = [[constants[i]]+x[8*i:8*i+8] for i in range(4)]
            expected = original(rows, q, twist=1)+[(x[g]-gv) % q]
            assert F(x, q) == tuple(expected)
    return F

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("upstream", type=Path)
    parser.add_argument("library", type=Path)
    parser.add_argument("indices", nargs="*", type=int)
    parser.add_argument("--emit-json", action="store_true")
    a = parser.parse_args()
    if any(i not in EXPECTED for i in a.indices):
        parser.error("allowed indices are 1, 22, and 76")
    for name, expected in INPUT_HASHES.items():
        assert sha256((a.upstream/name).read_bytes()).hexdigest() == expected, name
    sys.path.insert(0, str(a.upstream.resolve()))
    from ramified import residual, k

    # absolute() preserves /proc/self/fd symlinks used in the read-only replay.
    native = ctypes.CDLL(str(a.library.absolute())).f
    integer = ctypes.c_longlong
    native.argtypes = (ctypes.POINTER(integer), integer, integer, integer,
                       ctypes.c_int, integer, ctypes.POINTER(integer))
    native.restype = None
    catalog = json.loads((a.upstream/"final_cpp_canonical.json").read_bytes())
    for i in a.indices or EXPECTED:
        x = tuple(t for row in catalog[i][0] for t in row[1:])
        F = evaluator(native, residual, k, x)
        R, x1 = initial_chart(F, x)
        n3, parents = canonical_parents(F, R, x1)
        records = [(X, *fifth_count(F, R, X)) for X in parents]
        got = (n3, len(parents), sum(n > 0 for _, _, n in records),
               sum(n for _, _, n in records), digest(parents), digest(records))
        assert got == EXPECTED[i], (i, got)
        payload = {"index": i, "summary": got}
        if a.emit_json:
            payload.update(parents=parents, records=records)
        print(packed(payload), end="", flush=True)

if __name__ == "__main__":
    main()
