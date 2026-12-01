from itertools import combinations

labels = [3**c + 5**d for c, d in [(8, 8), (16, 8), (24, 80), (32, 80)]]
for p, expected in {
    7: (1, [(0, 3)], [(0, 3)]),
    11: (0, [], []),
    23: (1, [(0, 2)], []),
}.items():
    pairs = list(combinations(range(4), 2))
    edges = [(i, k) for i, k in pairs if (labels[i]-labels[k]) % p == 0]
    squares = [(i, k) for i, k in pairs if (labels[i]-labels[k]) % p**2 == 0]
    deficit = 4-len({s % p for s in labels})
    assert (deficit, edges, squares) == expected

def inert_square_root_if_norm(n):
    d, p = 1, 2
    while p*p <= n:
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        if p % 4 == 3:
            if a % 2:
                return 0
            d *= p**(a//2)
        p = 3 if p == 2 else p+2
    return 0 if n % 4 == 3 else d

lo, hi, r = 61900000, 62000000, 71
first = lo+1 + (r-lo-1) % 216
full, cutoff = [0, 0, 0], [0, 0, 0]
for n in range(first, hi+1, 216):
    d = [inert_square_root_if_norm(n-s) for s in labels[:2]]
    full[sum(x > 0 for x in d)] += 1
    cutoff[sum(x == 1 for x in d)] += 1
assert full == [127, 229, 107] and cutoff == [135, 233, 95]
assert (full[1]+2*full[2], 2*full[2]) == (443, 214)
print("native collision, square compatibility, and Boolean moments passed")