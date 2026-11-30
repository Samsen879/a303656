from collections import Counter
from itertools import product

p = 5
nodes = list(product(range(p), range(2)))
truth = (4, 3, 0, 2, 1, 2, 4)  # a_0,...,a_4,b,c

def decode(ask):
    z = [ask(i, y) for i, y in nodes]
    fits = [(b, c) for b, c in product(range(p), repeat=2)
            if sum((z[2*i+1]-z[2*i]-b-c*i) % p != 0
                   for i in range(p)) <= 1]
    assert len(fits) == 1
    b, c = fits[0]
    a = []
    for i in range(p):
        slope = (b+c*i) % p
        v = (z[2*i+1]-slope) % p
        a.append(v if z[2*i] == v else (ask(i, 2)-2*slope) % p)
    return (*a, b, c)

counts = Counter()
patterns = [(-1, 0)] + list(product(range(2*p), range(1, p)))
for bad, error in patterns:
    seen = []
    def ask(i, y):
        assert i+y <= 2*p and (i, y) not in seen
        value = truth[i] + (truth[p]+truth[p+1]*i)*y
        value += error if len(seen) == bad else 0
        seen.append((i, y))
        return value % p
    assert decode(ask) == truth
    counts[len(seen)] += 1

assert counts == {10: 1, 11: 40}
print(sorted(counts.items()))  # [(10, 1), (11, 40)]
