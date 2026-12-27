# python3 -I -B -S code/row_jets.py
from collections import Counter
from functools import cache
from itertools import combinations
from math import gcd, isqrt
from random import Random

rng = Random(87283)


@cache
def phi(n):
    a = [-1] + [0]*(n-1) + [1]
    for d in range(1, n):
        if n % d:
            continue
        f = phi(d)
        b = []
        while len(a) >= len(f):
            c = a[-1]
            b.append(c)
            for i, z in enumerate(reversed(f)):
                a[-i-1] -= c*z
            assert a.pop() == 0
        assert not any(a)
        a = b[::-1]
    return tuple(a)


@cache
def basis(q):
    f = phi(q)
    a = [1] + [0]*(len(f)-2)
    table = []
    for _ in range(q):
        table.append([(i, x) for i, x in enumerate(a) if x])
        c = a[-1]
        a = [x-y*c for x, y in zip([0]+a[:-1], f)]
    assert a == [1]+[0]*(len(f)-2)
    return table


def qfree(d, p):
    while d % p == 0:
        d //= p
    return d


def bound(d, q, S, k, p):
    h, r = qfree(d, p), qfree(q, p)
    l = h//r
    J = (k+l-1)//l
    assert l*J >= k and J <= (d//q)//l
    max_c = {}
    for a, num in Counter(t % h for t in S).items():
        max_c[a % r] = max(max_c.get(a % r, 0), num)
    return len(S)+l*sum(b+J-1 for b in max_c.values())


def ranks(d, q, S, k, p, width):
    n, m = d//q, len(S)
    P = Counter({(0, 0): 1})
    for t in S:
        A = Counter()
        for (i, j), u in P.items():
            A[i+1, j] += u
            A[i, (j+t) % d] -= u
        P = A
    f = len(phi(q))-1
    base = basis(q)
    columns = []
    for j in range(d):
        if j >= n*f:
            continue
        col = Counter()
        for (a, b), c in P.items():
            e, h = divmod(j+b, n)
            if n-h > k or c % p == 0:
                continue
            for i, z in base[e % q]:
                col[(a*k+n-1-h)*f+i] += c*z
        columns.append({i: u % p for i, u in col.items() if u % p})
    rows = {}
    for l in range(m+1, width+1):
        shift = (l-m-1)*k*f
        for col in columns:
            u = {i+shift: c for i, c in col.items()}
            while u:
                a = max(u)
                c = u[a]
                if a not in rows:
                    v = pow(c, -1, p)
                    rows[a] = {j: z*v % p for j, z in u.items()}
                    break
                for j, z in rows[a].items():
                    y = (u.get(j, 0)-c*z) % p
                    if y:
                        u[j] = y
                    elif j in u:
                        del u[j]
        yield l, len(rows), k*f*l


def verify(d, q, S, k, p, stats):
    n = d//q
    assert d == n*q and len(S)+k <= n
    assert all(gcd(t, d) == 1 for t in S)
    assert q % 3 == 0 or d % 3
    assert q % 5 == 0 or d % 5
    w = bound(d, q, S, k, p)
    assert w <= len(S)+qfree(d, p)*max(Counter(t % qfree(d, p) for t in S).values())+4*k
    if w*k*(len(phi(q))-1) > 550 or d*w > 14500:
        stats["above_demo_size"] += 1
        return
    full = None
    for l, r, t in ranks(d, q, S, k, p, w):
        if r == t and full is None:
            full = l
        if full is not None:
            assert r == t
        stats["ranks"] += 1
        stats["deficient"] += int(r < t)
    assert full is not None
    stats["systems"] += 1
    stats["tight"] += int(full == w)
    stats["mixed"] += int(d % 15 == 0)
    stats["ramified"] += int(q % p == 0)
    if S == (1,) and qfree(d, p) == 1:
        assert full == k+1 == w
        stats["exact_one"] += 1


def divide(d, S):
    u, v = qfree(d, 5), qfree(d, 3)
    assert u*v == d
    C = Counter(t % v for t in S)
    T = isqrt(len(S)*d)
    A = [t for t in S if v*C[t % v] <= T]
    B = [t for t in S if v*C[t % v] > T]
    assert len(A)+len(B) == len(S)
    for h, part in ((v, A), (u, B)):
        assert h*max(Counter(t % h for t in part).values(), default=0) <= T
    return bool(A and B)


def main():
    stats = Counter()
    for d, q in [(9, 3), (25, 5), (27, 3), (27, 9), (45, 15),
                 (75, 15), (81, 3), (81, 9), (125, 25), (135, 15),
                 (135, 45), (225, 15), (225, 75)]:
        U = tuple(i for i in range(d) if gcd(i, d) == 1)
        n = d//q
        for m in range(1, min(4, n-1)+1):
            sets = [U[:m], U[-m:]]+[tuple(rng.sample(U, m)) for _ in range(3)]
            if d == 9:
                sets = list(combinations(U, m))
            for S in sets:
                for k in sorted({1, min(3, n-m), min(6, n-m)}):
                    for p in (3, 5):
                        if d % p == 0:
                            verify(d, q, S, k, p, stats)
    print(sorted(stats.items()))
    total = both = 0
    for a in range(1, 6):
        for b in range(1, 5):
            d = 3**a*5**b
            U = [i for i in range(d) if gcd(i, d) == 1]
            for h in (3**a, 5**b):
                V = sorted(U, key=lambda t: t % h)
                for k in [2, 5, 18, 40]:
                    for n in (1, 2, 3):
                        m = max(1, len(U)//k)
                        S = sorted(set(V[:m//n]+rng.sample(U, m-m//n)))
                        both += divide(d, S)
                        total += 1
    print("partitions", total, "both parts nonempty", both)


if __name__ == '__main__':
    main()
