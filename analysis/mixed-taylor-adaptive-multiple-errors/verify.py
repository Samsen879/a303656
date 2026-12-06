from collections import Counter
from itertools import combinations, product

p, e, cap = 5, 2, 17
truth = ([1, 2, 0, 0, 2], 2, 3)

def decode(ask):
    Z = [[ask(i, y) for y in range(e+1)] for i in range(p)]
    fits = []
    for b, c in product(range(p), repeat=2):
        C = [Counter((v-(b+c*i)*y) % p for y, v in enumerate(Z[i]))
             for i in range(p)]
        L = [e+1-max(h.values()) for h in C]
        if sum(L) <= e:
            fits.append((b, c, C, L))
    assert len(fits) == 1
    b, c, C, L = fits[0]

    a = []
    for i, h in enumerate(C):
        budget = e-sum(L)+L[i]
        n = e+1
        candidates = [j for j in range(p) if n-h[j] <= budget]
        while len(candidates) > 1:
            h[(ask(i, n)-(b+c*i)*n) % p] += 1
            n += 1
            candidates = [j for j in candidates if n-h[j] <= budget]
        assert len(candidates) == 1
        a.append(candidates[0])
    return a, b, c

hist = Counter()
for k in range(e+1):
    for slots in combinations(range(cap), k):
        for values in product(range(1, p), repeat=k):
            errors = dict(zip(slots, values))
            seen = set()

            def ask(i, y):
                assert i+y <= 2*p and (i, y) not in seen
                a, b, c = truth
                v = a[i]+(b+c*i)*y+errors.get(len(seen), 0)
                seen.add((i, y))
                return v % p

            assert decode(ask) == truth and len(seen) <= cap
            hist[len(seen)] += 1

assert hist == {15: 1465, 16: 660, 17: 120}
print(sorted(hist.items()))
