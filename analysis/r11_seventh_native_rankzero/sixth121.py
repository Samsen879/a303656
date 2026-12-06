import json
from collections import Counter
from itertools import product
from pathlib import Path
import sys

import replay as r

p = 11
p2, p4, p6 = p**2, p**4, p**6


def mv(A, x):
    return tuple(r.dot(row, x) for row in A)


class UnitSchur:
    def __init__(self, A, p, q, rows, cols):
        self.rows = rows
        self.free_rows = [i for i in range(len(A)) if i not in rows]
        self.free_cols = [j for j in range(len(A[0])) if j not in cols]
        self.cols, self.q = cols, q
        m = len(rows)
        reg = [[A[i][j] % q for j in cols] + list(r.unit(m, h))
               for h, i in enumerate(rows)]
        for j in range(m):
            i = next(i for i in range(j, m) if reg[i][j] % p)
            reg[i], reg[j] = reg[j], reg[i]
            inv = pow(reg[j][j], -1, q)
            reg[j] = [v*inv % q for v in reg[j]]
            for i in range(m):
                if i != j:
                    reg[i] = [(u-reg[i][j]*v) % q
                              for u, v in zip(reg[i], reg[j])]
        self.inv = [row[m:] for row in reg]
        self.E = [[A[i][j] for j in self.free_cols] for i in rows]
        self.mix = [[r.dot([A[i][j] for j in cols], col) % q
                     for col in zip(*self.inv)] for i in self.free_rows]
        self.S = [self.project(col, q) for col in zip(*A)]
        assert not any(any(self.S[j]) for j in cols)

    def project(self, f, q):
        b = [f[i] for i in self.rows]
        return tuple((f[i]-r.dot(u, b)) % q
                     for i, u in zip(self.free_rows, self.mix))

    def graph(self, f, t):
        b = tuple(-f[i]-v for i, v in zip(self.rows, mv(self.E, t)))
        y = [0]*(len(self.cols)+len(self.free_cols))
        for j, v in zip(self.cols, mv(self.inv, b)):
            y[j] = v % self.q
        for j, v in zip(self.free_cols, t):
            y[j] = v % self.q
        return y


def central_jet(F, X, p):
    q = p**6
    cols = []
    for j in range(len(X)):
        e = r.unit(len(X), j)
        a, b = (F(r.add(X, e, s*p*p), q) for s in (1, -1))
        cols.append(r.divide(tuple((u-v)*pow(2, -1, q) % q
                                   for u, v in zip(a, b)), p*p))
    return list(zip(*cols))


def poly2(F, d, q):
    c = F((0,)*d)
    E = [r.unit(d, j) for j in range(d)]
    P, N = [F(e) for e in E], [F(r.negative(e)) for e in E]
    half = pow(2, -1, q)
    pol = {(0,)*d: c}
    for j, e in enumerate(E):
        pol[e] = tuple((a-b)*half % q for a, b in zip(P[j], N[j]))
        pol[r.add(e, e)] = tuple((a+b-2*x)*half % q
                                 for a, b, x in zip(P[j], N[j], c))
        for i in range(j):
            f = r.add(E[i], e)
            pol[f] = tuple((a-b-v+x) % q
                           for a, b, v, x in zip(F(f), P[i], P[j], c))
    return pol


def peval(pol, x):
    y = [0]*len(next(iter(pol.values())))
    for e, c in pol.items():
        term = 1
        for a, t in zip(e, x):
            if a:
                term *= t**a
        for i, u in enumerate(c):
            y[i] += u*term
    return tuple(y)


def derivative(pol, t):
    m, d = len(next(iter(pol.values()))), len(t)
    cols = [[0]*m for _ in range(d)]
    for a, c in pol.items():
        for j, h in enumerate(a):
            if h:
                v = h
                for i, e in enumerate(a):
                    v *= t[i]**(e-(i == j))
                for i, z in enumerate(c):
                    cols[j][i] += v*z
    return cols


def piv(A, p):
    M = [[v % p for v in row] for row in A]
    ans = []
    for j in range(len(M[0]) if M else 0):
        s = len(ans)
        z = next((i for i in range(s, len(M)) if M[i][j]), None)
        if z is not None:
            M[s], M[z] = M[z], M[s]
            a = pow(M[s][j], -1, p)
            for i in range(s+1, len(M)):
                M[i] = [(x-a*M[i][j]*y) % p for x, y in zip(M[i], M[s])]
            ans.append(j)
    return ans


def normal_form(F, X, p):
    """Compile k, rho, Gamma mod p², Lambda mod p, or an empty fibre."""
    q2, q4, q6 = p**2, p**4, p**6
    f = r.divide(F(X, q6), q2)
    A = central_jet(F, X, p)
    S = UnitSchur(A, p, q4, piv(zip(*A), p), piv(A, p))
    a = S.project(f, q4)
    if any(v % p for v in a):
        return None
    assert all(v % p == 0 for col in S.S for v in col)
    if not S.free_rows:
        zero = {(0,)*len(S.free_cols): ()}
        return len(S.free_cols), 0, zero, zero
    b = r.divide(a, p)
    B = [tuple(S.S[j][i]//p for j in S.free_cols)
         for i in range(len(S.free_rows))]
    T = UnitSchur(B, p, p**3, piv(zip(*B), p), piv(B, p))
    c = T.project(b, p**3)
    if any(v % p for v in c):
        return None
    c = r.divide(c, p)

    def Q_at(t):
        Y = S.graph(f, t)
        y = F(r.add(X, Y, q2), q6)
        h = r.divide(tuple((u-q2*(v+w)) % q6
                           for u, v, w in zip(y, f, mv(A, Y))), q4)
        return S.project(h, q2)

    Q = poly2(Q_at, len(S.free_cols), q2)
    D = [r.divide(T.S[j], p) for j in T.free_cols]
    d = len(D)

    def leading(s):
        t = T.graph(b, s)
        return t, peval(Q, t)

    def gamma(s):
        _, v = leading(s)
        return tuple((x+y+z) % q2 for x, y, z in
                     zip(c, r.lin(D, s, len(c)), T.project(v, q2)))

    def u1(s):
        _, v = leading(s)
        return tuple(-x % p for x in mv(T.inv, [v[i] for i in T.rows]))

    def matrix(s):
        t, _ = leading(s)
        J = derivative(Q, t)
        return [T.project(J[j], p) for j in T.cols]

    U = poly2(u1, d, p)
    zero = (0,)*d
    E = {zero: matrix(zero)}
    for j in range(d):
        e = r.unit(d, j)
        E[e] = [r.add(x, y, -1) for x, y in zip(matrix(e), E[zero])]
    Lambda = {}
    for a, M in E.items():
        for b0, v in U.items():
            e = r.add(a, b0)
            w = r.lin(M, v, len(c))
            Lambda[e] = tuple(x % p for x in r.add(
                Lambda.get(e, (0,)*len(c)), w))
    return len(S.free_cols), len(T.cols), poly2(gamma, d, q2), Lambda


def restrict(P, t, directions, quadratic=True):
    d = len(directions)
    out = {(0,)*d: tuple(v % p2 for v in peval(P, t))}
    dg = list(zip(*derivative(P, t)))
    for j, v in enumerate(directions):
        out[r.unit(d, j)] = tuple(x % p2 for x in mv(dg, v))
    if quadratic:
        H = {a: c for a, c in P.items() if sum(a) == 2}
        g = poly2(lambda z: peval(H, r.lin(directions, z, len(t))), d, p2)
        out.update((a, c) for a, c in g.items() if sum(a) == 2)
    return out


def left(Acols, m):
    return r.Frame(Acols, m).right


def root_count(P, m, d):
    if all(not any(c) for a, c in P.items() if sum(a) == 2):
        H = left([P[r.unit(d, j)] for j in range(d)], m)
        return 0 if any(r.matvec(H, P[(0,)*d])) else p**(d-m+len(H))
    T = r.constant_translation(P, d, m)
    return p**len(T.right)*sum(1 for _ in r.axis_roots(P, m, d, T.pivots))


def parent_count(F, X, row, col):
    S = UnitSchur(central_jet(F, X, p), p, p4, row, col)
    f = r.divide(F(X, p6), p2)
    assert len(S.free_cols) == 7 and len(S.free_rows) == 8
    assert all(v % p2 == 0 for c in S.S for v in c)
    assert all(v % p2 == 0 for v in S.project(f, p4))

    def gate(t):
        y = S.graph(f, t)
        u = F(r.add(X, y, p2), p6)
        assert all(v % p2 == 0 for v in u)
        return r.divide(S.project(u, p6), p4)

    P = poly2(gate, 7, p2)
    old = {a: tuple(v % p for v in c) for a, c in P.items()}
    T = r.constant_translation(old, 7, 8)
    roots = list(r.axis_roots(old, 8, 7, T.pivots))
    assert len(T.right) == 4 and len(roots) == 121
    common = {a: r.divide(c, p) for a, c in
              restrict(P, (0,)*7, T.right).items() if sum(a) == 2}
    total, ranks = 0, []
    for t in roots:
        H = left(derivative(P, t), 8)
        rank = 8-len(H)
        ranks.append(rank)
        E = {a: r.divide(c, p) for a, c in
             restrict(P, t, T.right, False).items()}
        E.update(common)
        E = {a: r.matvec(H, c) for a, c in E.items()}
        total += root_count(E, len(H), 4)*p**(21-rank)
        if not rank:
            singular = t
    assert sorted(ranks) == [0]+[1]*120
    return total, P, roots, T.right, singular, S.free_cols


def plane_basis(roots, D, t0):
    spans = [r.add(z, t0, -1) for z in roots]+list(D)
    pick = r.Frame(list(zip(*spans)), len(spans)).pivots
    L = [spans[i] for i in pick]
    assert len(L) == 6
    return L


def rank_zero(P, roots, D, t0):
    L = plane_basis(roots, D, t0)

    def plane_derivative(t):
        dg = list(zip(*derivative(P, t)))
        return tuple(v % p2 for ell in L for v in mv(dg, ell))

    b = plane_derivative(t0)
    shifts = list(D)+[r.add((0,)*7, r.unit(7, j), p) for j in range(7)]
    columns = [r.divide(tuple(v % p2 for v in r.add(
               plane_derivative(r.add(t0, d)), b, -1)), p) for d in shifts]
    system = r.Frame(list(zip(*columns)), len(shifts))
    z = system.solve(r.negative(r.divide(b, p)))
    if z is None:
        return 0
    E = {a: r.divide(c, p) for a, c in restrict(P, t0, D).items()}
    proj = restrict(E, z[:4], [v[:4] for v in system.right])
    proj = {a: tuple(v % p for v in c) for a, c in proj.items()}
    n = root_count(proj, 8, len(system.right))
    assert n % p**6 == 0
    return n//p**6


def main(path):
    for name, h in r.INPUT_HASHES.items():
        assert r.sha256((path/name).read_bytes()).hexdigest() == h
    sys.path.insert(0, str(path.resolve()))
    from ramified import residual, k
    x0 = tuple(t for row in json.loads(
        (path/"final_cpp_canonical.json").read_bytes())[76][0] for t in row[1:])
    assert x0[0] == 1

    def F(x, q):
        return tuple(residual([[k[i]]+list(x[8*i:8*i+8]) for i in range(4)],
                              q, twist=1))+((x[0]-1) % q,)

    R, x1 = r.initial_chart(F, x0)
    row = r.Frame(list(zip(*central_jet(F, x0, p))), 33).pivots
    col = R.pivots
    A, B, C = (0,0,1,9,0,3,9), (1,0,0,3,5,4,2), (0,1,3,9,8,7,3)
    table = (2,121,2,0,11,0,1,11,11,1,0)
    out, zero_gates = [], 0
    for a, b in product(range(p), repeat=2):
        t = r.add(r.add(A, B, a), C, b)
        X = tuple(v % p2 for v in r.shift(x1, R.right, t, p))
        n, P, roots, D, t0, free = parent_count(F, X, row, col)
        q = (b-3*a) % p
        assert n == table[q]*p**23
        z = rank_zero(P, roots, D, t0)
        assert z == (121 if q == 1 else 0)
        zero_gates += z
        out.append((X, n))
        if (a, b) == (0, 1):
            w = [1,1184960,1566005,97884,198581,1209652,1337182,252032,
                 872843,1054919,676703,128760,1144211,1031389,312895,1174800,
                 1099336,1378878,1606574,204407,1529024,494875,86141,661034,
                 1391184,14046,9700,50,7702,95,1199,132]
            assert not any(F(w, p6)) and tuple(v % p2 for v in w) == X
            t = tuple(((w[j]-X[j])//p2) % p2 for j in free)
            assert all(v % p2 == 0 for v in peval(P, t))
            dg = derivative(P, t)
            assert all(v % p == 0 for col0 in dg for v in col0)
            assert all(not any(c) for c in restrict(P, t0, D).values())
            L = plane_basis(roots, D, t0)
            assert all(v % p2 == 0 for ell in L for v in mv(list(zip(*dg)), ell))
            delta = r.divide(F(r.add(w, r.unit(32, 1), p**5), p6), p**5)
            assert delta == (0,4,2,3,2,1,7,8)+(0,)*25
            print("q=1 old/new ranks 0/0; native free digits", t)
    assert len({X for X, n in out}) == 121
    h = r.digest(sorted(out))
    assert h == "54031b256a67e6ab75a58b9dccf3c6c9bfa20d8ff352ca6be4768b18de2e5b68"
    print("parents", len(out), "N5", p**22, "N6", sum(n for X,n in out),
          "SHA256", h)
    print("q table in units of 11^23", table)
    print("rank-zero gate roots", zero_gates, "source points", zero_gates*p**20)


def toy():
    assert normal_form(lambda x,q: (x[0],), (0,), 3)[:2] == (0,0)
    assert normal_form(lambda x,q: (x[0],x[0]+3**5), (0,), 3)[2][()] == (3,)
    for p in (3, 5):
        for a, b, c in ((0,0,0), (0,1,0), (1,0,0), (1,0,2)):
            def F(z, q):
                x, y, w = z
                A = p*x+y*y
                B = x*y+p*b*y*y+p**3*a*y+p**5*c
                R = w+x+y*y+p*p
                return R+A, 2*R+2*A+B, 3*R+2*A+B

            k, rho, G, L = normal_form(F, (0,0,0), p)
            assert (k, rho) == (2,1)
            assert any(any(v) for e,v in L.items() if sum(e) == 3)
            roots = []
            for level in (5,6):
                m = p**level
                rr = set()
                for x, y in product(range(0,m,p*p), repeat=2):
                    if (p*x+y*y) % m == 0:
                        w = (-x-y*y-p*p) % m
                        if all(t % m == 0 for t in F((x,y,w),m)):
                            rr.add((x,y,w))
                roots.append(rr)
            old, new = roots
            n5 = sum(all(x % p == 0 for x in peval(G,(s,))) for s in range(p))
            n6 = sum(all((x+p*y) % (p*p) == 0
                         for x,y in zip(peval(G,(s,)), peval(L,(s,))))
                     for s in range(p*p))
            assert n5*p**(2*k-rho) == len(old) == p**4
            assert n6*p**(2*k-rho) == len(new)
            kids = Counter(tuple(x % p**5 for x in z) for z in new)
            assert set(kids) <= old and set(kids.values()) <= {p**k}
            assert Counter(y//(p*p) % p for x,y,w in new) == {
                s:p**4 for s in range(p) if (-s**3+b*s*s+a*s+c) % p == 0}
            print("toy", p, (a,b,c), len(old), len(new))
        s = p-1
        carry = (s*s-1)//p
        eta = -(carry*pow(2*s,-1,p)) % p
        assert eta == p-1 and ((s+p*eta)**2-1) % (p*p) == 0 and carry != 0
        print("nonzero carry", p, carry, eta)


if __name__ == "__main__":
    toy()
    main(Path(sys.argv[1]))
