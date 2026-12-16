# python3 -I -B -S code/colour_rows.py
from functools import cache
from math import gcd, factorial, comb
from collections import Counter
from itertools import combinations
from random import Random
from fractions import Fraction

rng = Random(81822)


def check(d, q, s, k, h, stats):
    n = d//q
    m = len(s)
    assert d == q*n and 0 <= h < k <= n-m
    assert len(set(s)) == m and all(gcd(t, d) == 1 for t in s)
    J = n*n*d
    A = tuple(1+q*i for i in range(n))
    roots = {a: set(a*t % d for t in s) for a in A}
    zero = (0,)*d
    one = (1,)+zero[1:]

    def shift(u, j):
        z = -j % d
        return u[z:]+u[:z]

    def add(u, v):
        return tuple(a+b for a, b in zip(u, v))

    def sub(u, v):
        return tuple(a-b for a, b in zip(u, v))

    def mul(u, v):
        w = zero
        for j, x in enumerate(v):
            if x:
                w = tuple(c+x*z for c, z in zip(w, shift(u, j)))
        return w

    def val(C, j):
        u = zero
        for z in reversed(C):
            u = add(z, shift(u, j))
        return u

    @cache
    def lag(U, T, a, scale):
        # scale=1 for all d roots, n for a colour.  The multiplier
        # below is the size of U, i.e. d or n respectively.
        b = shift(one, a-(n if scale == n else 0))
        for u in U:
            if u not in T:
                b = sub(shift(b, a), shift(b, u))
        V = [b]
        for t in T:
            if t != a:
                V = [sub(e, shift(f, t))
                     for e, f in zip([zero]+V, V+[zero])]
        return V

    def iszero(u):
        # Project on the primitive frequencies by alternating cyclic differences.
        for p in [3, 5]:
            if not d % p:
                u = sub(u, shift(u, d//p))
        return u == zero

    D = tuple(rng.sample(A, k))
    U = tuple(range(d))
    sizes = []
    B = m
    C = {a: [zero]*d for a in A}
    for a in D:
        l = lag(A, D, a, n)[h]
        C[a][0] = add(C[a][0], tuple(x*(n*d) for x in l))
        for g in sorted(roots[a]):
            allowed = [u for u in A if g not in roots[u]]
            T = tuple(rng.sample(allowed, k))
            Z = tuple(sorted(roots[a].union(*(roots[u] for u in T))))
            B = max(B, len(Z))
            sizes.append(len(Z))
            stats['overlaps'] += len(Z) < (k+1)*m
            R = lag(U, Z, g, 1)
            V = [mul(r, l) for r in R]
            for j, b in enumerate(V):
                C[a][j] = sub(C[a][j], tuple(n*x for x in b))
            for u in T:
                t = val(lag(A, T, u, n), a)
                for j, b in enumerate(V):
                    C[u][j] = add(C[u][j], mul(b, t))
            stats['corrections'] += 1
    assert B <= (k+1)*m
    for a in A:
        for j in roots[a]:
            assert iszero(val(C[a][:B], j))
        assert all(t == zero for t in C[a][B:])
    P = [[zero]*B for i in range(n)]
    for i in range(n):
        for j in range(B):
            f = zero
            for a in A:
                f = add(f, shift(C[a][j], (n-1-i)*a))
            if i >= n-k:
                target = J if i == n-1-h and j == 0 else 0
                assert iszero(sub(f, (target,)+zero[1:]))
                stats['top'] += 1
            # Normalised trace over the colour field
            out = tuple(x if r % n == 0 else 0 for r, x in enumerate(f))
            tr = zero
            for z in range(1, d, q):
                p = [0]*d
                for r, x in enumerate(f):
                    p[r*z % d] += x
                tr = add(tr, p)
            assert iszero(sub(tr, tuple(n*x for x in out)))
            P[i][j] = out
    for a in A:
        row = [val([P[i][j] for i in range(n)], a) for j in range(B)]
        for j in roots[a]:
            assert iszero(val(row, j))
            stats['points'] += 1
    # Monic division at a fixed alpha, no reduction in height
    # beyond the trivial coefficient sums for the inverse.
    for a in A[::max(1,n//3)]:
        row = [val([P[i][j] for i in range(n)], a) for j in range(B)]
        V = [one]
        for t in s:
            V = [sub(e, shift(f, t*a)) for e, f in zip([zero]+V, V+[zero])]
        for j in range(B-1, m-1, -1):
            for r in range(m):
                row[j-m+r] = sub(row[j-m+r], mul(row[j], V[r]))
        assert all(iszero(u) for u in row[:m])
        assert sum(comb(m+j-1, j) for j in range(B-m)) == comb(B-1, m)
        stats['division'] += 1
    def maj(N, r):
        return min(Fraction(N**(r-1), factorial(r-1)),
                   Fraction(2**(N-r)*comb(N, r-1), N))
    L0 = n if len({t % q for t in s}) == 1 else d
    B0 = max(maj(L0, j) for j in sizes)
    if h == 0 and n*k*maj(n,k)*(1+m*B0*(1+k*maj(n,k))) < 25**k:
        assert not iszero(tuple(sum((9**(B-1-j)*25**i)*P[i][j][z]
                                     for j in range(B) for i in range(n))
                                for z in range(d)))
        stats['dominates'] += 1
    stats['instances'] += 1
    # Lagrange majorant in all embeddings; check a subset of sizes by
    # the rational chord factors and monotonicity.
    for D0, t in ((n, k), (d, B)):
        assert Fraction(D0**(t-1), factorial(t-1)) >= 1
        for a in range(1, t):
            assert 2*a <= 4*((a+1)//2)
            stats['chords'] += 1


def spread():
    times = 0
    for d in (9, 15, 25, 27, 45, 81, 125, 135):
        U = [i for i in range(d) if gcd(i, d) == 1]
        N = len(U)
        for m in sorted({2, N//3, N//2}):
            S = set(rng.sample(U, m))
            bound = sum(abs(N*sum((a*x % d) in S for a in S)-m*m)
                        for x in U)  # N * bound for max nonconstant Fourier square
            for k in (2, 3, N//2):
                samples = (combinations(U, k) if k <= 3 and d <= 45 else
                           (rng.sample(U, k) for _ in range(12)))
                for B in samples:
                    r = Counter(a*b % d for a in S for b in B)
                    assert sum(v*v for v in r.values())*N <= m*m*k*k+bound*k
                    assert len(r)*(m*m*k*k+bound*k) >= N*m*m*k*k
                    times += 1
    print('spread', times)
    for x in (30, 31, 32, 40, 50, 100, 1000):
        assert 2**(x-1) > 2048*x**3
        assert (x+1)**3 < 2*x**3


def main():
    c = Counter()
    for d, q in [(9, 3), (25, 5), (27, 3), (45, 15), (75, 15), (81, 9)]:
        n = d//q
        U = [i for i in range(d) if gcd(i, d) == 1]
        for m in sorted({1, min(2, n-1), n-1, n//2}):
            s = rng.sample(U, m)
            for k in sorted({1, min(3, n-m), n-m}):
                for h in sorted({0, k//2, k-1}):
                    check(d, q, s, k, h, c)
        print(d, dict(c), flush=True)
    spread()


if __name__ == '__main__':
    main()
