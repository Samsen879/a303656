"""Deterministic replay of the canonical three-distinct-shift charts."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt


def shift(label):
    c, d = label
    return 3**c + 5**d


def norm(w):
    return w[0]*w[0] + w[1]*w[1]


def dot(u, v):
    return u[0]*v[0] + u[1]*v[1]


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def add(u, v):
    return u[0]+v[0], u[1]+v[1]


def sub(u, v):
    return u[0]-v[0], u[1]-v[1]


def scale(k, v):
    return k*v[0], k*v[1]


def perp(w):
    return -w[1], w[0]


def canonical(w):
    return 0 <= w[0] <= w[1]


def ceil_div(a, b):
    return -((-a)//b)


def ceil_sqrt(a):
    return isqrt(a-1)+1 if a else 0


def availability(t, lower, upper):
    return max(0, lower.__floor__()-t+1), upper.__floor__()-t


def bezout(w):
    a, b = w
    r, s = abs(a), abs(b)
    x, next_x, y, next_y = 1, 0, 0, 1
    while s:
        q, rem = divmod(r, s)
        r, s = s, rem
        x, next_x = next_x, x-q*next_x
        y, next_y = next_y, y-q*next_y
    assert r == 1
    out = (x if a >= 0 else -x, y if b >= 0 else -y)
    assert dot(w, out) == 1
    return out


def signed_divisors(n):
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            yield d
            yield -d
            if d*d != n:
                yield n//d
                yield -(n//d)


def primitive_directions(a):
    for x in range(isqrt(a)+1):
        y = isqrt(a-x*x)
        if x*x+y*y != a or gcd(x, y) != 1:
            continue
        if y > 0:
            yield x, y
            if x > 0:
                yield x, -y
        else:
            yield x, 0


def clip(low, high, offset, slope):
    if slope > 0:
        low = max(low, ceil_div(-offset, slope))
    elif slope < 0:
        high = min(high, (-offset)//slope)
    elif offset < 0:
        high = low-1
    return low, high


def line_points(w, u, offsets, lo, hi):
    a = norm(w)
    upper_sq = a*hi-u*u
    lower_sq = max(0, a*lo-u*u)
    if upper_sq < lower_sq:
        return
    upper, lower = isqrt(upper_sq), ceil_sqrt(lower_sq)
    v0 = scale(u, bezout(w))
    step = perp(w)
    z0 = det(w, v0)
    parts = ((-upper, -lower), (lower, upper)) if lower else ((-upper, upper),)
    for l, r in parts:
        low, high = ceil_div(l-z0, a), (r-z0)//a
        for d in ((0, 0), *offsets):
            p = add(v0, d)
            low, high = clip(low, high, p[0], step[0])
            low, high = clip(low, high, p[1]-p[0], step[1]-step[0])
        for z in range(low, high+1):
            yield add(v0, scale(z, step))


def rank_one(shifts, lower, upper):
    s, u, t = shifts
    h1, h2 = t-u, t-s
    lo, hi = availability(t, lower, upper)
    output = set()
    if hi < lo:
        return output
    for m1, m2 in product(signed_divisors(h1), signed_divisors(h2)):
        if m1 == m2:
            continue
        a, rem = divmod(h2//m2-h1//m1, m2-m1)
        if a <= 0 or rem:
            continue
        b = h1//m1-m1*a
        if b % 2:
            continue
        for w in primitive_directions(a):
            d1, d2 = scale(m1, w), scale(m2, w)
            for v in line_points(w, b//2, (d1, d2), lo, hi):
                item = t+norm(v), v, add(v, d1), add(v, d2)
                assert item not in output
                output.add(item)
    return output


def rank_two(shifts, lower, upper):
    s, u, t = shifts
    h1, h2 = t-u, t-s
    lo, hi = availability(t, lower, upper)
    output = set()
    if hi < lo:
        return output
    bound = isqrt(hi+h2)
    axis = range(-bound, bound+1)
    differences = [(v, norm(v)) for v in product(axis, repeat=2) if v != (0, 0)]
    for d1, n1 in differences:
        g = gcd(*d1)
        a1 = h1-n1
        if a1 % (2*g):
            continue
        w = (d1[0]//g, d1[1]//g)
        q = perp(bezout(w))
        u0 = a1//(2*g)
        assert det(w, q) == 1
        for d2, n2 in differences:
            b = det(w, d2)
            if not b:
                continue
            a = det(d2, q)
            z, rem = divmod(h2-n2-2*a*u0, 2*b)
            delta = g*b
            a2 = h2-n2
            nx = a1*d2[1]-d1[1]*a2
            ny = d1[0]*a2-a1*d2[0]
            assert (rem == 0) == (nx % (2*delta) == ny % (2*delta) == 0)
            if rem:
                continue
            v = q[1]*u0-w[1]*z, w[0]*z-q[0]*u0
            assert v == (nx//(2*delta), ny//(2*delta))
            first, second = add(v, d1), add(v, d2)
            if lo <= norm(v) <= hi and all(map(canonical, (v, first, second))):
                assert norm(first)-norm(v) == h1 and norm(second)-norm(v) == h2
                output.add((t+norm(v), v, first, second))
    return output


def norm_table(bound):
    table = defaultdict(list)
    for y in range(isqrt(bound)+1):
        for x in range(y+1):
            if x*x+y*y <= bound:
                table[x*x+y*y].append((x, y))
    return table


def direct(shifts, lower, upper):
    s, u, t = shifts
    lo, hi = availability(t, lower, upper)
    if hi < lo:
        return set()
    table = norm_table(hi+t-s)
    return {(t+k, v, a, b) for k in range(lo, hi+1)
            for v, a, b in product(table[k], table[k+t-u], table[k+t-s])}


def check_geometry(points, shifts, upper):
    _, _, t = shifts
    T = ceil_sqrt(upper.__floor__()-min(shifts))
    H = t-min(shifts)
    for n, v, a, b in points:
        assert norm(v) == n-t
        d1, d2 = sub(a, v), sub(b, v)
        S1, S2 = add(a, v), add(b, v)
        assert sub(S1, d1) == sub(S2, d2) == scale(2, v)
        assert det(d1, perp(S1)) == t-shifts[1]
        assert det(d2, perp(S2)) == H
        delta = abs(det(d1, d2))
        if delta:
            n1, n2 = norm(d1), norm(d2)
            n3 = norm(sub(d1, d2))
            center_numerator = (n1*d2[1]-n2*d1[1], d1[0]*n2-d2[0]*n1)
            assert norm(center_numerator) == n1*n2*n3
            longest = max(n1,n2,n3)
            ceiling = 4*H+2*ceil_sqrt(delta*T)
            assert longest <= ceiling**2


def native_tests():
    X = F(107, 4)
    cases = (((0, 0), (0, 1), (1, 1)),
             ((0, 0), (1, 1), (2, 0)),
             ((1, 1), (0, 2), (1, 2)),
             ((1, 1), (0, 2), (3, 0)),
             ((0, 0), (1, 0), (1, 1)))
    for labels in cases:
        shifts = tuple(map(shift, labels))
        for lower, upper in ((F(0), X), (X, 2*X)):
            one, two = rank_one(shifts, lower, upper), rank_two(shifts, lower, upper)
            assert not one & two and one | two == direct(shifts, lower, upper)
            check_geometry(one | two, shifts, upper)
            small = sum(0 < abs(det(sub(a, v), sub(b, v))) <= 2 for _, v, a, b in two)
            print(f"{labels} shifts {shifts} cut ({lower},{upper}]: "
                  f"rank one {len(one)}, rank two {len(two)}, |det|<=2 {small}.")

    for labels in cases[2:4]:
        shifts = tuple(map(shift, labels))
        atom = {(28, (0, 0), (1, 1), (2, 4))}
        assert direct(shifts, F(27), F(28)) == rank_two(shifts, F(27), F(28)) == atom
        assert not rank_one(shifts, F(27), F(28))
        assert not direct(shifts, F(28), F(28))
    print("The zero-vector atom at 28 is present for both labels and absent at the open cut.")

    ray = {(10+2*k*k, (k, k), (k-1, k+1), (k-2, k+2)) for k in range(2, 201)}
    assert ray | {(10, (0, 0), (1, 1), (2, 2))} == rank_one((2, 8, 10), F(0), F(10+2*200**2))
    print("Native rank-one sector matches the atom and the ray through k=200.")


def repeated_label_test():
    X = F(107, 4)
    labels = ((0, 0), (1, 1), (0, 2), (1, 2), (3, 0))
    mult = Counter(map(shift, labels))
    table = norm_table((2*X).__floor__())
    totals = Counter()
    for n in range(X.__floor__()+1, (2*X).__floor__()+1):
        r = {s: len(table[n-s]) for s in mult}
        explicit = Counter()
        for a, b, c in product(labels, repeat=3):
            s, t, u = map(shift, (a, b, c))
            explicit[len({s,t,u})] += r[s]*r[t]*r[u]
        equal = sum((m*r[s])**3 for s, m in mult.items())
        two = 3*sum((mult[s]*r[s])**2*mult[t]*r[t] for s,t in product(mult, repeat=2) if s != t)
        distinct = 6*sum(mult[s]*mult[t]*mult[u]*r[s]*r[t]*r[u] for s,t,u in combinations(mult, 3))
        assert dict(explicit) == {1: equal, 2: two, 3: distinct}
        totals.update(explicit)
        if n == 28:
            assert mult[28]**3*r[28]**3 == 8
            assert 6*mult[8]*mult[26]*mult[28]*r[8]*r[26]*r[28] == 12
    print(f"Ordered triple totals by one, two, three numerical shifts: "
          f"{tuple(totals[k] for k in (1,2,3))}.")


def negative_controls():
    X = F(107, 4)
    lower, upper = X.__floor__(), (2*X).__floor__()
    table = norm_table(upper)
    shifts = (2, 4, 8)
    pair_counts = tuple(sum(len(table[n-s])*len(table[n-t]) for n in range(lower+1, upper+1))
                        for s,t in combinations(shifts, 2))
    assert pair_counts == (2,3,7) and not direct(shifts, X, 2*X)
    print(f"Finite pair-product control at shifts {shifts}: pair counts {pair_counts}, triple zero.")

    shifts = (2, 6, 8)
    for depth in range(1, 5):
        m = 5**depth
        sq = Counter(x*x % m for x in range(m))
        norms = [0]*m
        for x, nx in sq.items():
            for y, ny in sq.items():
                norms[(x+y) % m] += nx*ny
        pair = F(sum(norms[(n-shifts[0]) % m]*norms[(n-shifts[1]) % m] for n in range(m)), m**3)
        triple = F(sum(norms[(n-shifts[0]) % m]*norms[(n-shifts[1]) % m]*
                       norms[(n-shifts[2]) % m] for n in range(m)), m**4)
        assert pair == F(24,25) and triple == F(112,125)
        assert triple != pair**2 and triple != pair**3
    print("Native split-prime lift control: pair mass 24/25, triple mass 112/125 at all tested depths.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    native_tests()
    repeated_label_test()
    negative_controls()
