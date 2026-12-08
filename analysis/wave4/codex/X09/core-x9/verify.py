"""Exact arithmetic controls. No target scan."""

from math import isqrt


def inspect(w, z):
    assert w > 0 and w % 8 == 5 and 0 < z <= isqrt(w)
    root = isqrt(w)
    divisors = [h for h in range(1, root + 1, 2) if w % h == 0]
    prefix = sum(1 if h % 4 == 1 else -1 for h in divisors if h <= z)
    negative = [(h, w // h, (h + w // h) // 2)
                for h in divisors if h > z and h % 4 == 3]
    eligible = [j for j in range(root + 1, (z*z + w - 1) // (2*z) + 1)
                if j % 4 == 1 and (j*j - w - 4) % 32 == 0]
    assert all(j in eligible for _, _, j in negative)
    squares = {a*a for a in range(root + 1)}
    r2 = 4 * sum(w - a*a in squares for a in range(1, root + 1))
    assert r2 == 8 * sum(1 if h % 4 == 1 else -1 for h in divisors)
    return prefix, eligible, negative, r2


def pair(w, other, z):
    assert (w - other) % 32 == 16
    rows = [inspect(v, z) for v in (w, other)]
    assert not (set(rows[0][1]) & set(rows[1][1]))
    lower = 8 * max(0, sum(s - len(js) for s, js, _, _ in rows))
    assert lower <= sum(r2 for _, _, _, r2 in rows)
    print(w, other, z, rows, "lower", lower)
    return rows, lower


if __name__ == "__main__":
    assert pair(11023 - 2, 11023 - 626, 79) == (
        [(1, [105], [(103, 107, 105)], 0), (2, [], [], 16)], 16)
    assert pair(21, 69, 2)[1] == 0
    for x, y in ((1025, 2), (1029, 22), (1353, 26), (2025, 30)):
        w = x*x + y*y
        assert isqrt(w) == x and y % 4 == 2 and 2*y*y <= x
        rows, lower = pair(w, w-624, x-isqrt(x))
        assert all(not js and not negative for _, js, negative, _ in rows)
        assert lower >= 16
