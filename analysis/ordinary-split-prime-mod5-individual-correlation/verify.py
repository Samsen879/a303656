"""Exact local, parity-chart, and native-window replay for the mod-5 theorem."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


DUPLICATE_LABELS = ((1, 2), (3, 0))


def shift(label):
    c, d = label
    return 3**c + 5**d


def v5(h):
    result = 0
    while h % 5 == 0:
        h //= 5
        result += 1
    return result


def shares(h, s=0):
    e = v5(h)
    if e == 0:
        return tuple(F(3, 10) if (r-s) % 5 in (0, h % 5) else F(2, 15)
                     for r in range(5))
    nonzero = F(2, 15) / sum(F(1, 5**i) for i in range(e+1))
    return tuple(1-4*nonzero if r == s % 5 else nonzero for r in range(5))


def lifted_norm_mass(h, depth):
    modulus = 5**depth
    pairs = Counter((a*a+b*b) % modulus for a, b in product(range(modulus), repeat=2))
    products = Counter(a*b % modulus for a, b in product(range(modulus), repeat=2))
    assert pairs == products
    by_residue = [0] * 5
    for k in range(modulus):
        by_residue[k % 5] += pairs[k] * pairs[(k-h) % modulus]
    return tuple(F(n, modulus**3) for n in by_residue)


def determinant(m):
    a, b, c, d = m
    return a*d-b*c


def frobenius(m):
    return sum(x*x for x in m)


def reduced_pivot_shares(h, chart):
    half_gap = h // 2
    det = half_gap // 2 if chart == "E" else half_gap
    inverse_scale = 1 if chart == "E" else 3
    ways = [F(0)] * 5
    for i in range(v5(det)+1):
        g = 5**i
        for A, B, c, d in product(range(5), repeat=4):
            if (A, B) == (0, 0) or (A*d-B*c-det//g) % 5:
                continue
            m = g*A, g*B, c, d
            r = (half_gap + inverse_scale*frobenius(m)) % 5
            ways[r] += F(1, g)
    return tuple(count/sum(ways) for count in ways)


def local_tests():
    for h in (2, 4, 10, 20, 50, 100, 250):
        e = v5(h)
        expected_mass = F(24, 25) * sum(F(1, 5**i) for i in range(e+1))
        mass = lifted_norm_mass(h, e+1)
        assert sum(mass) == expected_mass
        expected_shares = shares(h)
        assert tuple(x/expected_mass for x in mass) == expected_shares
        if e <= 1:
            assert lifted_norm_mass(h, e+2) == mass
        assert reduced_pivot_shares(h, "O") == expected_shares
        if h % 4 == 0:
            assert reduced_pivot_shares(h, "E") == expected_shares
        print(f"gap {h:3}, v5={e}, local shares " + " ".join(map(str, expected_shares)))


def pivot_tests():
    cases = ("E", "O/even A", "O/odd A")
    hits = set()
    for case, delta, A, B, c in product(cases, (1, 2, 5, 10, 25, 50),
                                         range(2, 13), range(-12, 13), range(-12, 13)):
        if gcd(A, B) != 1:
            continue
        quotient, remainder = divmod(delta+B*c, A)
        if case == "E":
            q, observed, scale, parity, required = A, B*c, 1, True, None
        elif case == "O/even A" and A % 2 == 0:
            # B is odd. The quotient has the parity opposite to the gap.
            q, observed, scale = 2*A, B*c, 1
            parity, required = c % 2 == delta % 2, 1-delta % 2
        elif case == "O/odd A" and A % 2:
            q, observed, scale = A, B*c, 1
            parity, required = B % 2 == 0 and c % 2 == 1-delta % 2, delta % 2
            if parity:
                observed, scale = (B//2)*(c//2) if delta % 2 else (B//2)*c, 4 if delta % 2 else 2
        else:
            continue
        actual = parity and remainder == 0 and (required is None or quotient % 2 == required)
        base = A*required if case == "O/even A" else 0
        graph = parity and (scale*observed-base+delta) % q == 0
        assert graph == actual
        if A % 5 == 0:
            for residue in range(5):
                representative = residue
                if case == "O/even A" and representative % 2 != required:
                    representative += 5
                lifted = parity and (scale*observed-A*representative+delta) % (5*q) == 0
                assert lifted == (actual and quotient % 5 == residue)
        if actual:
            hits.add((case, A % 5 == 0, delta % 5 == 0))
    assert hits == set(product(cases, (False, True), (False, True)))
    print("Primitive pivot graphs and lifted mod-5 fourth-entry tests passed.")


def direct_matrix(u, v):
    dx, dy = (x-y for x, y in zip(u, v))
    sx, sy = (x+y for x, y in zip(u, v))
    assert dx % 2 == dy % 2 == sx % 2 == sy % 2
    if dx % 2 == 0:
        return "E", (dx//2, dy//2, -sy//2, sx//2)
    return "O", ((dx+dy)//2, (dx-dy)//2, (sy-sx)//2, (sy+sx)//2)


def inverse_matrix(m, chart, half_gap):
    a, b, c, d = m
    if chart == "E":
        return (d+a, b-c), (d-a, -c-b)
    row1 = a % 2, b % 2
    row2 = c % 2, d % 2
    if sum(row1) != 1 or sum(row2) != 1:
        return None
    if (row1 != row2) != (half_gap % 2 == 1):
        return None
    dx, dy = a+b, a-b
    sx, sy = d-c, d+c
    return ((sx+dx)//2, (sy+dy)//2), ((sx-dx)//2, (sy-dy)//2)


def matrix_cut(s, t, lower, upper, chart):
    half_gap = (t-s)//2
    if upper < t or (chart == "E" and half_gap % 2):
        return set()
    factor = 1 if chart == "E" else 2
    det = half_gap//2 if chart == "E" else half_gap
    bound_sq = (factor*(upper-s-half_gap)).__floor__()
    bound = isqrt(bound_sq)
    axis = range(-bound, bound+1)
    output = set()
    for a, b, c in product(axis, repeat=3):
        numerator = det+b*c
        if a != 0:
            if numerator % a != 0:
                continue
            candidates = (numerator//a,)
        elif numerator == 0:
            candidates = axis
        else:
            continue
        for d in candidates:
            m = a, b, c, d
            norm = frobenius(m)
            if norm > bound_sq:
                continue
            n = s+half_gap+F(norm, factor)
            if not lower < n <= upper:
                continue
            vectors = inverse_matrix(m, chart, half_gap)
            if vectors is None:
                continue
            u, v = vectors
            assert n.denominator == 1 and direct_matrix(u, v) == (chart, m)
            assert sum(x*x for x in u) == n-s and sum(x*x for x in v) == n-t
            if all(0 <= x <= y for x, y in vectors):
                output.add((int(n), chart, m))
    return output


def direct_cut(s, t, lower, upper):
    ans = set()
    end = upper.__floor__()
    if end < t:
        return ans
    norms = {}
    for b in range(isqrt(end-s)+1):
        for a in range(b+1):
            norms.setdefault(a*a+b*b, []).append((a, b))
    for n in range(max(t, lower.__floor__()+1), end+1):
        for u, v in product(norms.get(n-s, ()), norms.get(n-t, ())):
            chart, m = direct_matrix(u, v)
            ans.add((n, chart, m))
    return ans


def check_native(label_a, label_b, lower, upper, verbose=True):
    s, t = shift(label_a), shift(label_b)
    direct = direct_cut(s, t, lower, upper)
    even = matrix_cut(s, t, lower, upper, "E")
    odd = matrix_cut(s, t, lower, upper, "O")
    assert direct == even | odd and not (even & odd)
    buckets = tuple(sum(n % 5 == r for n, _, _ in direct) for r in range(5))
    if verbose:
        print(f"shifts {s:2},{t:3}, cut ({lower},{upper}]: "
              f"E/O={len(even)}/{len(odd)}, mod 5 {buckets}")
    return direct


def native_tests():
    check_native((0, 2), DUPLICATE_LABELS[0], F(107, 4), F(107, 2))
    for duplicate in DUPLICATE_LABELS:
        cut = check_native((0, 2), duplicate, F(27), F(28), verbose=False)
        assert len(cut) == 1 and next(iter(cut))[0] == 28
        assert not check_native((0, 2), duplicate, F(28), F(28), verbose=False)
    for left, right in (((1, 0), (1, 1)), ((1, 0), (2, 1)),
                        ((1, 1), DUPLICATE_LABELS[0]), ((0, 0), (3, 2)),
                        (DUPLICATE_LABELS[0], (1, 3))):
        t = shift(right)
        result = check_native(left, right, F(t)-F(5, 4), F(t)+F(143, 4))
        if (t-shift(left)) % 4 == 0:
            assert {chart for _, chart, _ in result} == {"E", "O"}
    # Two nonzero isotropic vectors at singular v5(h)=1.
    s, t, n = 4, 14, 24
    u, v = (2, 4), (1, 3)
    assert sum(x*x for x in u) == n-s and sum(x*x for x in v) == n-t
    assert all(any(x % 5 for x in w) for w in (u, v)) and n % 5 == s % 5 == t % 5
    chart, m = direct_matrix(u, v)
    assert chart == "O" and any(x % 5 for x in m)
    # A zero matrix and a nonzero rank-one matrix occur at the same v5(h)=2 atom.
    atom = check_native((0, 0), (3, 2), F(51), F(52), verbose=False)
    assert len(atom) == 2 and {any(x % 5 for x in m) for _, _, m in atom} == {True, False}
    print("Both labels of 28 and the exact endpoint, isotropic and zero-matrix controls passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact replay checks execute.")
    local_tests()
    pivot_tests()
    native_tests()
