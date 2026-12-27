# OPENBLAS_NUM_THREADS=1 python3 -I -B code/rectangular_lift.py
from math import comb, gcd, prod
from decimal import Decimal as Dec, localcontext
from itertools import product
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from random import Random
from pathlib import Path
from runpy import run_path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_filtration import ht2, Matrix
from sympy.matrices.normalforms import hermite_normal_form

kit = run_path("code/row_jets.py")
phi, basis = kit["phi"], kit["basis"]
rng = Random(836)
stat = Counter()


def coeff(d, u):
    z = [0]*(len(phi(d))-1)
    for i, t in basis(d)[u % d]:
        z[i] = t
    return z


def terms(L, B):
    return list(product(range(L), range(B)))


def reduction(d, S, L, B):
    # X^i Y^j reduced by the two monic equations, in the additive power basis.
    n, m = len(phi(d))-1, len(S)
    P = Counter()
    for eps in product((0, 1), repeat=m):
        P[m-sum(eps), sum(e*t for e, t in zip(eps, S)) % d] += (-1)**sum(eps)

    @cache
    def mon(i, j):
        if i < m:
            return [0]*(i*n)+coeff(d, j)+[0]*((m-1-i)*n)
        z = [0]*(m*n)
        for (x, y), a in P.items():
            if a and x < m:
                z = [u-a*v for u, v in zip(z, mon(i-m+x, (j+y) % d))]
        return z

    return Matrix([mon(i, j) for i, j in terms(L, B)]).T, mon


def kernel_trial(d, S, L, B):
    R, mon = reduction(d, S, L, B)
    rows = [list(map(int, a)) for a in R.tolist()]
    n, m = R.shape
    steps = []
    for i in range(n):
        while True:
            j = min((j for j in range(i, m) if rows[i][j]),
                    key=lambda j: abs(rows[i][j]))
            if j != i:
                for u in rows[i:]:
                    u[i], u[j] = u[j], u[i]
                steps.append((i, j, None))
            for j in range(i+1, m):
                c = rows[i][j]//rows[i][i]
                if c:
                    for u in rows[i:]:
                        u[j] -= c*u[i]
                    steps.append((i, j, c))
            if not any(rows[i][i+1:]):
                assert abs(rows[i][i]) == 1
                break

    def back(z):
        z = z[:]
        for i, j, c in reversed(steps):
            if c is None:
                z[i], z[j] = z[j], z[i]
            else:
                z[i] -= c*z[j]
        return z

    def val(z):
        return [sum(int(a)*int(b) for a, b in zip(row, z)) for row in R.tolist()]

    assert hermite_normal_form(R) == Matrix.eye(n)
    stat["integral_images"] += 1
    if n > 28 or m-n < 1 or m > 90:
        return
    K = [back([int(t == i) for t in range(m)]) for i in range(n, m)]
    F = Matrix(K)
    assert R*F.T == Matrix.zeros(n, m-n)
    G = F*F.T
    for i, j in [(d-1, d+2), (d+1, 2*d-1), (L+1, B+2)]:
        y = mon(i, j)
        z = [0]*m
        for t in range(n):
            z[t] = (y[t]-sum(a*b for a, b in zip(z, rows[t])))*rows[t][t]
        z = Matrix(back(z))
        # Exact orthogonal representative and closest integer on each kernel axis.
        coef = G.inv()*F*z
        y0 = z-F.T*coef
        r = z-F.T*coef.applyfunc(round)
        assert R*y0 == Matrix(y) and not any(F*y0)
        assert R*r == Matrix(y) and all(t.is_integer for t in r)
        assert sum(map(abs, r-y0))*2 <= sum(map(abs, F))
        stat["rounding"] += 1
        stat["nontrivial"] += int(r != z)


def box_tests():
    for d in (5, 7, 9, 15, 25, 27, 45):
        U = [i for i in range(1, d) if gcd(i, d) == 1]
        n = len(U)
        for m in range(1, min(n, 4)+1):
            if n*m > 58 or m == n:
                continue
            for S in sorted({tuple(U[:m]), tuple(rng.sample(U, m))}):
                for B in sorted({m, n-1, (m+n)//2}):
                    L = 2*(n*m//(B+1)) + n*(n-B-1)//(n-m)
                    if L*B <= 185:
                        kernel_trial(d, S, L, B)


def rows(d, labels, L, B):
    # X=z^s(1+t)^a, Y=z(1+t)^b. Keep full orbits with given jet lengths.
    return Matrix([list(x) for s, a, b, length in labels
                   for h in range(length)
                   for x in zip(*[[v*comb(a*i+b*j, h)
                                   for v in coeff(d, s*i+j)] for i, j in terms(L, B)])])


def mult(F, G):
    H = Counter()
    for (a, b), c in F.items():
        for (i, j), z in G.items():
            H[a+i, b+j] += c*z
    return H


def thick_test():
    for d in [3, 5, 7, 9]:
        U = [i for i in range(1, d) if gcd(i, d) == 1]
        for h in [2, 3, 4]:
            for a, b in ((1, 0), (0, 1), (2, 1)):
                labels = [(1, a, b, h), (d-1, 1, 1, 2)]
                if len(U) > 2:
                    labels.append((U[1], 1, 1, 1))
                simple = [(s, x, y, 1) for s, x, y, r in labels]
                F = {(0, 0): 1}
                for G, power in [({(1, 0): 1, (0, 1): -1}, h-1),
                                 ({(1, 1): 1, (0, 0): -1}, 2)]:
                    for _ in range(power):
                        F = mult(F, G)
                L, B = 3, len(U)
                full = terms(L+h+1, B+h+1)
                def mul_rows(A):
                    out = Matrix.zeros(A.rows, L*B)
                    for (x, y), c in F.items():
                        out += c*A[:, [full.index((i+x, j+y)) for i, j in terms(L, B)]]
                    return out
                V = rows(d, labels, L+h+1, B+h+1)
                E = rows(d, simple, L+h+1, B+h+1)
                W, Z = mul_rows(V), mul_rows(E)
                J = rows(d, simple[2:], L, B) if len(U)>2 else Matrix.zeros(0, L*B)
                H = rows(d, simple[:1]+simple[2:], L, B)
                assert W.rank() == W.col_join(H).rank() == H.rows
                assert Z.rank() == Z.col_join(J).rank() == J.rows
                assert W.rank()-Z.rank() == len(U)
                stat["socle_images"] += 1
                if d <= 5 and h == 2:
                    # U0 obtained by deleting the last derivative on the first orbit.
                    A0 = V[[i for i in range(V.rows)
                             if i < (h-1)*len(U) or i >= h*len(U)], :]
                    u = ht2(J) if J.rows else 1
                    assert ht2(H)*ht2(A0) <= u*ht2(V)*sum(map(abs, F.values()))**(2*len(U))
                    stat["quotient_heights"] += 1


def pair(a, b):
    assert gcd(a, b) == 1
    return a, b


def derivatives(A, t, z, L, B):
    # Two pairs of projective coordinates and their tangent.
    x, x0, y, y0 = A
    def at(i, j):
        e = (i, L-i, j, B-j)
        s = 0
        for l in range(4):
            if e[l]:
                s += e[l]*z[l]*prod(u**(w-(r == l)) for r, (u, w) in enumerate(zip(A, e)))
        return s if t else x**i*x0**(L-i)*y**j*y0**(B-j)
    return [at(i, j) for i in range(L+1) for j in range(B+1)]


def pressure():
    # Full signs as reference grid. At each place use the best homogeneous
    # X^2-X0^2 or Y^2-Y0^2 with monomial padding on both axes.
    G = [(x, 1, y, 1) for x, y in product((-1, 1), repeat=2)]
    D = [(0, 1, 1, 0), (1, 1, 4, 3), (9, 1, 25, 1), (5, 3, 1, 1),
         (2, 1, 3, 5), (1, 0, 7, 2), (2, 3, 1, 0)]
    def mat(A, l, b, h):
        return Matrix([derivatives(P, i, (P[1], -P[0], P[3], -P[2]), l, b)
                       for P in A for i in range(h)])
    for a, b in [(3, 5), (5, 3), (4, 4)]:
        E = mat(G, a, b, 1)
        HE = ht2(E)
        for A in [[P] for P in D]+[D[1:3], D[5:]]:
            for h in [1, 2]:
                R = mat(A, 1, 1, h)
                if R.rank() != R.rows:
                    continue
                V = E.col_join(mat(A, a, b, h))
                w = Q(1)
                for x, x0, y, y0 in A:
                    pair(x, x0)
                    pair(y, y0)
                    X, Y = max(abs(x), abs(x0)), max(abs(y), abs(y0))
                    u, v = abs(x*x-x0*x0), abs(y*y-y0*y0)
                    w *= Q(max(X**(a-3)*Y**(b-1)*u, X**(a-1)*Y**(b-3)*v),
                           2*gcd(u, v))**h
                    stat["axis"] += int(not (x*x0*y*y0))
                    stat["one_torsion"] += int(u*v == 0)
                assert ht2(V)*len(A)**(2*R.rows) >= HE*ht2(R)*w**2
                stat["pressure"] += 1


def constants():
    with localcontext() as ctx:
        ctx.prec = 80
        for j in [60, 61, 70, 100, 150, 200, 500, 1000, 5000]:
            k = Dec(10)**j
            ln = k.ln()
            t = 1000/k.sqrt()
            m = 3/k
            M = 10**6*m*(1+ln)+k**(-40)
            for c in [1/k.sqrt(), 10**10*ln/k]:
                assert 4*2*t/k**10+4*M+10*m+1000/k**3<c/10
                assert 12/c*64*(1/k if c == 1/k.sqrt() else 1/k**3) < t
                assert Dec('1.0002')*200*t < Dec(".5")
                assert c/4 > 1/k**3
                assert 2*m/(200*t) + 2*m < 400*t
                stat["constants"] += 1


if __name__ == "__main__":
    box_tests()
    print("box", sorted(stat.items()), flush=True)
    thick_test()
    pressure()
    constants()
    print("total", sorted(stat.items()))
