"""Independent exact arithmetic for the dyadic shell and fixed-triple scopes."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt


def representations(n):
    if n < 0:
        return set()
    return {(a, b) for a in range(isqrt(n // 2) + 1)
            if (b := isqrt(n - a * a))**2 == n - a * a}


def norm(w):
    return w[0]**2 + w[1]**2


def minus(w, v):
    return w[0] - v[0], w[1] - v[1]


def det(w, v):
    return w[0] * v[1] - w[1] * v[0]


def shift(label):
    return 3**label[0] + 5**label[1]


def pair_occurrences(shifts, lower, upper):
    u, t = shifts
    return {(n - t, left, right)
            for n in range(lower.__floor__() + 1, upper.__floor__() + 1)
            for left, right in product(representations(n - u), representations(n - t))}


def twice(a, b):
    return b - a, b + a


def shell(shifts, lower, upper):
    observed = pair_occurrences(shifts, lower, upper)
    profile = Counter(k % 4 for k, _, _ in observed)
    u, t = shifts
    assert (t - u) % 4 == 0
    lower_index = ((lower - t) / 4).__floor__()
    upper_index = ((upper - t) / 4).__floor__()
    assert Fraction(lower - t, 4).__floor__() == lower_index
    restored = {(4 * k, twice(*twice(*a)), twice(*twice(*b)))
                for k in range(lower_index + 1, upper_index + 1)
                for a, b in product(representations(k + (t - u) // 4), representations(k))}
    assert {p for p in observed if p[0] % 4 == 0} == restored
    assert all(norm(a) % 4 == norm(b) % 4 == k % 4 for k, a, b in observed)
    return tuple(profile[i] for i in range(4))


def triple(shifts, lower, upper):
    return {(n, *vs) for n in range(lower.__floor__() + 1, upper.__floor__() + 1)
            for vs in product(*(representations(n - s) for s in reversed(shifts)))}


def rank_det(point):
    _, v, u, s = point
    return det(minus(u, v), minus(s, v))


def signed_divisors(h):
    return {d * sign for d in range(1, h + 1) if h % d == 0 for sign in (-1, 1)}


def rank_one_by_line(shifts, lower, upper):
    s, u, t = shifts
    h1, h2 = t - u, t - s
    bound = isqrt(max(0, upper.__floor__() - t))
    output = set()
    for m1, m2 in product(signed_divisors(h1), signed_divisors(h2)):
        if m1 == m2:
            continue
        a, rest = divmod(h2 // m2 - h1 // m1, m2 - m1)
        twice_dot = h1 // m1 - m1 * a
        if rest or a <= 0 or twice_dot % 2:
            continue
        # Enumerate directions without a Gaussian factorization or a Bézout choice.
        for x in range(0, isqrt(a) + 1):
            yy = a - x * x
            y0 = isqrt(yy)
            if y0**2 != yy:
                continue
            for y in {y0, -y0}:
                if (x == 0 and y <= 0) or gcd(x, y) != 1:
                    continue
                if x == 0:
                    fixed = twice_dot // (2 * y)
                    line = ((j, fixed) for j in range(bound + 1))
                else:
                    line = ((v, j) for j in range(bound + 1)
                            if (v := (twice_dot // 2 - j * y) // x) * x + j * y == twice_dot // 2)
                for v in line:
                    n = norm(v) + t
                    vectors = (v, (v[0] + m1 * x, v[1] + m1 * y),
                               (v[0] + m2 * x, v[1] + m2 * y))
                    if lower < n <= upper and all(0 <= a0 <= b0 for a0, b0 in vectors):
                        record = (n, *vectors)
                        assert record not in output
                        output.add(record)
    return output


def check_rank_two(point, shifts):
    n, v, u, s = point
    d, e = minus(u, v), minus(s, v)
    signed = det(d, e)
    assert signed
    g = gcd(*d)
    w = d[0] // g, d[1] // g
    h1, h2 = shifts[2] - shifts[1], shifts[2] - shifts[0]
    a0 = (h1 // g - g * norm(w))
    assert h1 % g == 0 and a0 % 2 == 0
    # Use a different unimodular companion for each signed occurrence.
    if w[0]:
        qx = -pow(w[1], -1, abs(w[0])) + 2 * w[0]
        qy = (1 + w[1] * qx) // w[0]
    else:
        qx, qy = -w[1], 2 * w[1]
    q = qx, qy
    assert det(w, q) == 1
    alpha, beta = det(e, q), det(w, e)
    assert beta == signed // g
    z, remainder = divmod(h2 - norm(e) - alpha * a0, 2 * beta)
    assert not remainder
    assert v == (qy * (a0 // 2) - w[1] * z, -qx * (a0 // 2) + w[0] * z)
    # Check the longest-side bound after rebasing the literal triple.
    side_squares = sorted(norm(minus(a, b)) for a, b in combinations((v, u, s), 2))
    a2 = side_squares[-1]
    a_up, t_up = isqrt(a2) + 1, isqrt(n - shifts[0]) + 1
    assert a2 <= 4 * abs(signed) * t_up + 4 * h2 * a_up


def split_local(prime, power):
    mod = prime**power
    # Since -1 is a square, the number of norm representations equals
    # the sum, over choices of one factor, of its possible partners.
    divisors = Counter(gcd(a, mod) for a in range(mod))
    mass = [sum(g * c for g, c in divisors.items() if r % g == 0) for r in range(mod)]
    for shifts in combinations((2, 6, 8), 2):
        numerator = sum(mass[(x - shifts[0]) % mod] * mass[(x - shifts[1]) % mod] for x in range(mod))
        assert Fraction(numerator, mod**3) == Fraction(24, 25)
    numerator = sum(mass[(x - 2) % mod] * mass[(x - 6) % mod] * mass[(x - 8) % mod] for x in range(mod))
    assert Fraction(numerator, mod**4) == Fraction(112, 125)


def main():
    for e in range(6):
        for n in range(65):
            def iterate(pair):
                for _ in range(e):
                    pair = twice(*pair)
                return pair
            assert representations((1 << e) * n) == {iterate(pair) for pair in representations(n)}
    assert shell((4, 8), Fraction(27, 4), Fraction(87, 2)) == (4, 6, 0, 0)
    assert shell((2, 10), Fraction(35, 4), Fraction(91, 2)) == (3, 6, 4, 0)
    assert pair_occurrences((4, 8), Fraction(31, 4), Fraction(8)) == {(0, (0, 2), (0, 0))}
    assert {a[0] for a in pair_occurrences((4, 8), Fraction(8), Fraction(37, 4))} == {1}
    for h in range(4, 41, 4):
        for k in range(0, 101, 4):
            assert not representations(k + 3) and (h % 8 != 4 or
                not (representations(k + 2) and representations(k + 2 + h)))
    print("Dyadic fibers, native shell profiles, negative translated floors, and zero-atom endpoints passed.")

    lower, middle, upper = Fraction(0), Fraction(107, 4), Fraction(107, 2)
    for shifts in ((2, 6, 8), (2, 8, 10), (8, 26, 28), (2, 4, 8)):
        for lo, hi in [(lower, middle), (middle, upper)]:
            points = triple(shifts, lo, hi)
            assert {p for p in points if not rank_det(p)} == rank_one_by_line(shifts, lo, hi)
            for p in points:
                if rank_det(p):
                    check_rank_two(p, shifts)
    for u, s in combinations(range(1, 14), 2):
        shifts = (14 - s, 14 - u, 14)
        points = triple(shifts, Fraction(-3, 4), Fraction(501, 4))
        assert {p for p in points if not rank_det(p)} == rank_one_by_line(shifts, Fraction(-3, 4), Fraction(501, 4))
        for p in points:
            if rank_det(p):
                check_rank_two(p, shifts)
    assert all(len(triple((2, 6, 8), low, high)) == 1 for low, high in [(lower, middle), (middle, upper)])
    assert all(abs(rank_det(p)) == 2 for p in triple((2, 6, 8), lower, upper))
    assert rank_one_by_line((2, 8, 10), lower, Fraction(80010)) == {(10, (0, 0), (1, 1), (2, 2))} | {
        (10 + 2 * k * k, (k, k), (k - 1, k + 1), (k - 2, k + 2)) for k in range(2, 201)}
    atom = (28, (0, 0), (1, 1), (2, 4))
    assert atom in triple((8, 26, 28), Fraction(111, 4), Fraction(28))
    assert atom not in triple((8, 26, 28), Fraction(28), Fraction(113, 4))
    assert shift((1, 2)) == shift((3, 0)) == 28
    assert tuple(len(pair_occurrences(p, middle, upper)) for p in combinations((2, 4, 8), 2)) == (2, 3, 7)
    assert not triple((2, 4, 8), middle, upper)
    for power in range(1, 6):
        split_local(5, power)
    print("78 fixed-gap comparisons, the sharp native ray, repeated labels, rank-two pivots and split-5 controls passed.")


if __name__ == "__main__":
    assert __debug__
    main()
