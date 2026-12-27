# python3 -I -B -S code/row_hankel.py
from runpy import run_path
from itertools import combinations
from collections import Counter
from math import gcd
from random import Random

kit = run_path("code/row_jets.py")
phi, ranks = kit["phi"], kit["ranks"]
rng = Random(120823)


def width(d, q, S, k):
    n = d//q
    m = len(S)
    r = n*m//(n-k+1)
    return 2*r+n*len(set(t % q for t in S))*(k-1)//(n-m)


def verify(d, q, S, k, stats):
    w = width(d, q, S, k)
    n = d//q
    assert k+len(S) <= n
    assert all(gcd(s, d) == 1 for s in S)
    if w*k*(len(phi(q))-1) > 400 or w*d > 9600:
        stats["above_demo_size"] += 1
        return
    for p in [2, 3, 5, 7, 11]:
        exact = None
        for l, r, t in ranks(d, q, S, k, p, w):
            if r == t and exact is None:
                exact = l
            if exact is not None:
                assert r == t
            stats["ranks"] += 1
            stats["deficient"] += int(r < t)
        assert exact is not None, (d, q, S, k, p)
        stats["full_at_bound"] += 1
        stats["tight"] += int(exact == w)
        stats["p_divides_d"] += int(d % p == 0)
        stats["q_not_squarefree"] += int(any(q % (b*b) == 0 for b in range(2, q)))
        stats["last_k"] += int(k+len(S) == n)
        if S == (1,):
            assert exact == k+1 <= w
            stats["single"] += 1


def vert(p, d, q):
    n = d//q
    h = d
    while h % p == 0:
        h //= p
    r = q
    while r % p == 0:
        r //= p
    e = n//(h//r)
    U = [i for i in range(d) if gcd(i, d) == 1]
    total = 0
    for s in [U[:1], U[:2], U[1::3], U]:
        if not s:
            continue
        rows = Counter()
        for j in range(h//r):
            mult = Counter((1+r*j)*t % h for t in s)
            for v, b in mult.items():
                rows[v] += min(e, b)
                assert b+e-1 <= d//h
        assert max(rows.values()) <= len(s)
        total += len(rows)
    return total


def main():
    stats = Counter()
    for d, q in [(4, 2), (8, 2), (9, 3), (12, 6), (16, 4), (25, 5), (27, 3),
                 (27, 9), (32, 2), (36, 6), (45, 15), (49, 7), (63, 21),
                 (75, 15), (81, 3), (125, 5), (135, 15), (225, 15)]:
        n = d//q
        U = tuple(i for i in range(d) if gcd(i, d) == 1)
        for m in range(1, min(4, n-1, len(U))+1):
            sets = sorted({U[:m], tuple(sorted(rng.sample(U, m)))})
            if d in (8, 9):
                sets = list(combinations(U, m))
            for S in sets:
                for k in sorted({1, min(4, n-m), n-m}):
                    verify(d, q, S, k, stats)
        for p in [2, 3, 5, 7, 11]:
            stats["vertical_lengths"] += vert(p, d, q)
    print(sorted(stats.items()))


main()
