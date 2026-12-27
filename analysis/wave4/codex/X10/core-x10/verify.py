from math import isqrt


def folded_head(w, z):
    return sum(
        1 if h % 4 == 1 else -1
        for h in range(1, z + 1, 2)
        if w % h == 0
    )


def midpoints(w, z, residue):
    # The upper endpoint inequality is strict and uses exact integers.
    stop = (z * z + w - 1) // (2 * z)
    return [
        j
        for j in range(isqrt(w) + 1, stop + 1)
        if j % 4 == residue and (j * j - w) % 32 == 4
    ]


def square_hits(w, z, residue):
    return [
        j for j in midpoints(w, z, residue)
        if isqrt(j * j - w) ** 2 == j * j - w
    ]


assert square_hits(11021, 79, 1) == [105]
assert square_hits(85, 4, 3) == [11]
assert folded_head(85, isqrt(85)) - folded_head(85, 4) == 1
for x in (500000077, 500000167):
    assert x % 2 == 1 and x % 9 == 1 and x % 5 == 2
    n = x * x + 24
    z = x - isqrt(x)
    pairs = [(c, 12) for c in (5, 9) if 2 * (3**c + 5**12) <= x]
    assert pairs, (x, pairs)
    for c, d in pairs:
        w = n - 3**c - 5**d
        assert w % 9 == 6 and w % 5 == 0 and w % 8 == 5
        assert midpoints(w, z, 1) == midpoints(w, z, 3) == []
    print(x, z, pairs)
