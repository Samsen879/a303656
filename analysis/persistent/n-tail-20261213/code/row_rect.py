# python3 -I -B -S code/row_rect.py
from collections import Counter
from functools import cache
from math import gcd, isqrt
from random import Random

rng = Random(907828)


@cache
def root(d):
    fac = [i for i in range(2, d+1) if d % i == 0 and
           all(i % t for t in range(2, isqrt(i)+1))]
    for j in range(1, 200):
        p = d*j+1
        if any(p % t == 0 for t in range(2, isqrt(p)+1)):
            continue
        for a in range(2, p):
            v = pow(a, j, p)
            if all(pow(v, d//t, p) != 1 for t in fac):
                return p, [pow(v, i, p) for i in range(d)]
    raise AssertionError


def rank(d, q, S, L, b):
    if not S:
        return 0
    p, z = root(d)
    G = [(t*j % d, j) for j in range(1, d, q) for t in S]
    rows = {}
    for u in range(L):
        for v in range(b):
            col = [z[(u*x+v*y) % d] for x, y in G]
            for h, f in enumerate(col):
                if not f:
                    continue
                if h not in rows:
                    inv = pow(f, -1, p)
                    rows[h] = [a*inv % p for a in col[h:]]
                    break
                for t, c in enumerate(rows[h], h):
                    col[t] = (col[t]-c*f) % p
            if len(rows) == len(G):
                return len(G)
    return len(rows)


def witness(d, q, S, L, b, c, stats):
    n = d//q
    m = len(S)
    best = None
    for a in range(1, n*m//(b+1)+1):
        h0 = (n*m-(b+1)*a)//c
        for v in range(-h0, h0+1):
            if v == 0 or gcd(a, v) != 1:
                continue
            cnt = Counter(j*(a*t+v) % d for t in S for j in range(1, d, q))
            for z, count in cnt.items():
                h = d//gcd(z, d)
                g = gcd(h, q)
                sig = z//(d//h)
                T = {t for t in S if (a*t+v) % (d//h) == 0 and
                     gcd((a*t+v)//(d//h), h) == 1 and
                     ((a*t+v)//(d//h)-sig) % g == 0}
                assert count == len(T)*(n*g//h)
                stats["lines"] += 1
                if count < (b+1)*a+c*abs(v):
                    continue
                assert h*((b+1)*a+c*abs(v)) <= len(T)*d
                loss = count-L*b+max(0, L-a)*max(0, b-abs(v))
                if best is None or loss > best[0]:
                    best = loss, h*a, h*v, T
    return best


def verify(d, q, S, L, b, stats):
    n, m = d//q, len(S)
    r = n*m//(b+1)
    c = L-2*r+1
    assert 0 < m <= b < n and L >= 6*r
    x, y, erased = 0, 0, 0
    T = set(S)
    while T:
        key = witness(d, q, T, L, b, c, stats)
        if not key:
            break
        loss, i, j, B = key
        if not erased and loss > 0:
            stats["forced_failure"] += 1
        assert B <= T and all((i*t+j) % d == 0 for t in B)
        x += i
        y += abs(j)
        T -= B
        erased += 1
    assert x*(b+1)+y*c <= d*(m-len(T))
    stats["sets"] += 1
    stats["multiple"] += int(erased >= 2)
    stats["blocks"] += erased
    if n*m <= 110 and n*m*L*b <= 90000:
        rr = rank(d, q, T, L, b)
        assert rr == n*len(T), (d, S, T, L, b, rr)
        stats["retained_rank"] += 1
        if erased:
            r0 = rank(d, q, S, L, b)
            if witness(d, q, set(S), L, b, c, Counter())[0] > 0:
                assert r0 < n*m
            stats["smaller_mod"] += int(r0 < n*m)
            stats["full_but_deleted"] += int(r0 == n*m)


def main():
    assert 9**4*3**9 < 8**9 and 25*3**4 < 8**4
    assert 9**12 > 3**14
    stats = Counter()
    for d, q in [(27, 3), (81, 3), (125, 5), (135, 15), (225, 15),
                 (243, 3), (405, 15), (625, 5), (675, 15), (1215, 15)]:
        n = d//q
        U = [i for i in range(1, d) if gcd(d, i) == 1]
        for b in sorted({n//2, n*3//5, n*4//5}):
            for m in range(1, min(4, b)+1):
                w = 6*(n*m//(b+1))
                for S in {tuple(U[:m]), tuple(sorted(rng.sample(U, m))),
                          tuple(([1, d-1]+U[1:])[:m])}:
                    verify(d, q, S, w, b, stats)
    print(sorted(stats.items()))


main()
