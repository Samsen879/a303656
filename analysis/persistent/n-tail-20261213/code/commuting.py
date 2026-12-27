# python3 -I -B -S code/commuting.py
from collections import Counter
from itertools import combinations, product
from math import gcd
from functools import cache


@cache
def lam(d, s):
    if d == 1:
        return 1
    return min([d] + [j + min(j*s % d, -j*s % d)
                      for j in range(1, d)])


def price(d, S):
    g = gcd(d, *(s-S[0] for s in S))
    return (d//g)*lam(g, S[0] % g)


def cost(d, S):
    if not S:
        return 0
    return min(price(d, (S[0],)+tuple(a)) + cost(d, tuple(
        t for t in S[1:] if t not in a))
               for k in range(len(S))
               for a in combinations(S[1:], k))


def tree(d, r, S):
    if len(S) == 1:
        return price(d, S)
    g = r*gcd(d, *(s-S[0] for s in S))
    parts = {s % g for s in S}
    return min(price(d, S),
               sum(tree(d, r, tuple(t for t in S if t % g == h))
                   for h in parts))


def width(points):
    return sum(max(a)-min(a) for a in zip(*points))


def cubes(d, S, A, B):
    pts = list(product(range(A+1), range(B+1)))
    ls = [{(i, j): (i+s*j) % d for i, j in pts} for s in S]
    fibres = [{t: {p for p in pts if f[p] == t} for t in set(f.values())}
              for f in ls]
    z = []

    def generate(h):
        if h == 1 << len(S):
            if min(x for x, y in z) == min(y for x, y in z) == 0:
                yield tuple(z)
            return
        choices = [fibres[i][ls[i][z[h ^ (1 << i)]]]
                   for i in range(len(S)) if h >> i & 1]
        for p in sorted(set.intersection(*choices)) if choices else pts:
            z.append(p)
            yield from generate(h+1)
            z.pop()
    yield from generate(0)


def split(z, S, d, r, counter):
    W = width(z)
    if len(S) == 1:
        assert price(d, S) <= W
        return
    g = gcd(d, *(s-S[0] for s in S))
    if price(d, S) <= 2*W:
        counter['block'] += 1
        return
    parts = {}
    for a, s in enumerate(S):
        parts.setdefault(s % (g*r), []).append(a)
    proj = []
    for ids in parts.values():
        f = [sum(((h >> j) & 1) << i for j, i in enumerate(ids))
             for h in range(1 << len(ids))]
        v = tuple(z[k] for k in f)
        proj.append(v)
        split(v, tuple(S[i] for i in ids), d, r, counter)
    assert len(parts) > 1 and W == sum(width(v) for v in proj)
    for h, p in enumerate(z):
        for a in range(2):
            assert p[a] == z[0][a] + sum(
                v[sum(((h >> i) & 1) << j for j, i in enumerate(ids))][a]
                - z[0][a] for v, ids in zip(proj, parts.values()))
    counter['split'] += 1


def check(d, r, S, A, B, counter):
    budget = cost(d, S)
    assert budget == tree(d, r, S)
    for z in cubes(d, S, A, B):
        counter['maps'] += 1
        if (Counter(z[h] for h in range(len(z)) if h.bit_count() % 2 == 0) ==
                Counter(z[h] for h in range(len(z)) if h.bit_count() % 2)):
            continue
        counter['active'] += 1
        W = width(z)
        assert budget <= 2*W
        if budget > W and counter['saving'] == 0:
            value = sum((-1)**h.bit_count()*9**x*25**y
                        for h, (x, y) in enumerate(z))
            print('strict', d, S, z, W, budget, value)
            assert value == -35687184
        counter['saving'] += budget > W
        split(z, S, d, r, counter)


def main():
    c = Counter()
    for d, r, a, n in [(3, 3, 2, 3), (5, 5, 3, 3), (7, 7, 4, 3),
                       (9, 3, 4, 3), (25, 5, 6, 2), (27, 3, 6, 2)]:
        for k in range(2, n+1):
            for S in combinations(range(d), k):
                check(d, r, S, a, a, c)
    print(sorted(c.items()))
    for d, r in [(27, 3), (81, 3), (125, 5), (243, 3)]:
        S = tuple(i for i in range(d//r) if i % r and lam(d, i) >= r)
        print('d,S,price', d, len(S), tree(d, r, S))
        assert tree(d, r, S) >= r*len(S)
    for d, r in [(3**15, 3), (5**12, 5), (7**10, 7)]:
        a = 0
        t = d
        while t > 1:
            t //= r
            a += 1
        R = r**(a//5)
        assert R**5 <= d and (d-d//r) - (2*R-1)**2*R**2 >= d//2
    print('mixed', [price(15, S) for S in [(1, 4), (4, 14), (1, 4, 14)]])


if __name__ == "__main__":
    main()
