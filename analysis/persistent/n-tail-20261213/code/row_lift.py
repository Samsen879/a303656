# python3 -I -B -S code/row_lift.py
from collections import Counter
from itertools import product
from runpy import run_path
from math import gcd
from random import Random

kit = run_path("code/row_jets.py")
phi, basis = kit["phi"], kit["basis"]
rng = Random(320828)


def lift(q, n, S, k, stats):
    d, m, f = q*n, len(S), len(phi(q))-1
    w = 2*(n*m//(n-k+1)) + n*len({s % q for s in S})*(k-1)//(n-m)
    N, M = k*w*f, n*(w-m)*f
    if N > 120 or M > 450:
        stats["skip"] += 1
        return
    rows = [[0]*M for _ in range(N)]
    for j in range(M):
        a, b = divmod(j, n*f)
        for eps in product((0, 1), repeat=m):
            i = a+m-sum(eps)
            t = b+sum(e*s for e, s in zip(eps, S))
            h, v = divmod(t, n)
            if v < n-k:
                continue
            for r, c in basis(q)[h % q]:
                rows[(i*k+n-1-v)*f+r][j] += (-1)**sum(eps)*c
    original = [row[:] for row in rows]
    changes = []
    for i in range(N):
        while True:
            pivot = min((j for j in range(i, M) if rows[i][j]),
                        key=lambda j: abs(rows[i][j]))
            if pivot != i:
                for row in rows[i:]:
                    row[i], row[pivot] = row[pivot], row[i]
                changes.append(("swap", i, pivot, 0))
            for j in range(i+1, M):
                x = rows[i][j]//rows[i][i]
                if x:
                    for row in rows[i:]:
                        row[j] -= x*row[i]
                    changes.append(("shear", i, j, x))
            if not any(rows[i][i+1:]):
                assert abs(rows[i][i]) == 1
                break
    for t in range(0, N, f):
        z = [0]*M
        for i in range(N):
            z[i] = rows[i][i]*((i == t)-sum(x*y for x, y in zip(rows[i], z)))
        for how, i, j, x in reversed(changes):
            if how == "swap":
                z[i], z[j] = z[j], z[i]
            else:
                z[i] -= x*z[j]
        for i in range(N):
            assert sum(x*y for x, y in zip(original[i], z)) == (i == t)
        total = sum(map(abs, z))
        assert total <= M*(M+1)*(q*2**m)**N
        stats["max_l1"] = max(stats["max_l1"], total)
        stats["right_sides"] += 1
    stats["integer"] += 1


def local(p, m, L, j, h, stats):
    # Y is the local parameter.  Use A=Y^n,
    # C=prod_{a<m}(X-a-Y), P=C+Y^(n-j);
    # b_i = Y^j sum_{a<m} (a+Y)^i.  Denote the extra width by h.
    k = j+L
    n = (m+2)*k+h
    assert n*m//(n-k+1) == m and L >= 2*m
    b = [[0]*n for _ in range(L)]
    for a in range(m):
        v = [0]*n
        v[j] = 1
        for i in range(L):
            b[i] = [(s+t) % p for s, t in zip(b[i], v)]
            v = [(a*s+t) % p for s, t in zip(v, [0]+v[:-1])]
    C = {(0, 0): 1}
    for a in range(m):
        D = Counter()
        for (i, t), c in C.items():
            D[i+1, t] += c
            D[i, t] -= a*c
            D[i, t+1] -= c
        C = D
    for i in range(L-m):
        w = b[i][j:]+[0]*j
        assert not any(w[k-j:])
        for add in (0, 1):
            u = [0]*n
            for (a, t), z in list(C.items())+[((0, n-j), add)]:
                for v in range(t, n):
                    u[v] += z*b[i+a][v-t]
            assert not any(x % p for x in u)
    # Rank modulo A from the full expanded Hankel columns.
    pivots = {}
    for t in range(n):
        for i in range(L-m+1):
            col = {a*n+t+s: c for a in range(m)
                   for s, c in enumerate(b[a+i][:n-t]) if c}
            while col:
                u = min(col)
                f = col[u]
                if u not in pivots:
                    pivots[u] = {v: c*pow(f, -1, p) % p for v, c in col.items()}
                    break
                for v, c in pivots[u].items():
                    z = (col.get(v, 0)-f*c) % p
                    if z:
                        col[v] = z
                    else:
                        col.pop(v, None)
    # Distinct constants give a unit Vandermonde. C=0 leaves Y^(n-j)=0.
    D = max(v for (a, v), c in C.items() if c % p)
    assert D == m
    assert len(pivots) == m*(n-j)
    assert (L-2*m+1)*D <= m*(k-1)
    assert m*(n-k+1)+(L-2*m+1)*D <= len(pivots)
    stats["local"] += 1
    stats["loss"] += int(j > 0)


def main():
    stats = Counter()
    for q, n in [(2, 4), (2, 8), (3, 3), (3, 9), (5, 5), (7, 7), (15, 3)]:
        units = [t for t in range(q*n) if gcd(t, q*n) == 1]
        for m in range(1, min(3, n-1)+1):
            for k in range(1, min(4, n-m)+1):
                S = rng.sample(units, m)
                lift(q, n, S, k, stats)
    for p in (2, 3, 5, 7):
        for m in range(1, min(p, 4)+1):
            for j in (0, 1, 3):
                for e in (0, 1, 2):
                    local(p, m, 2*m+e, j, e, stats)
    print(sorted(stats.items()))


main()
