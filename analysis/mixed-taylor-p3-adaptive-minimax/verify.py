from functools import cache
from itertools import product

P = range(3)
Q = list(product(P, repeat=2))
W = [tuple((a[i] + (b+c*i)*y) % 3 for i, y in Q)
     for *a, b, c in product(P, repeat=5)]
assert len(set(W)) == 243
assert min(sum(v != 0 for v in w) for w in W if any(w)) == 3

masks = [[sum(1 << j for j, w in enumerate(W) if w[q] == v)
          for v in P] for q in range(9)]

def weight(A, B, d):
    return (1+2*d)*A.bit_count() + B.bit_count()

expanded = {}

@cache
def wins(A, B, d):
    if (A | B).bit_count() <= 1:
        return True
    if d == 0 or weight(A, B, d) > 3**d:
        return False
    expanded[d] = expanded.get(d, 0) + 1
    for row in masks:
        children = [(A & m, (B & m) | (A & ~m)) for m in row]
        children.sort(key=lambda z: weight(*z, d-1), reverse=True)
        if all(wins(*z, d-1) for z in children):
            return True
    return False

assert not wins((1 << len(W))-1, 0, 8)
print(sorted(expanded.items()))
# [(2, 162), (3, 81), (4, 108), (5, 81), (6, 36), (7, 9), (8, 1)]
