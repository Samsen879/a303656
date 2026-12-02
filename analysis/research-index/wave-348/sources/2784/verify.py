"""Exact joint pivot, determinant-stratum, norm, and native mod-15 replay."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, prod

from chart_controls import direct_cut, inverse_matrix, matrix_cut, shift


def v(p, n):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def phi(n):
    return sum(gcd(x, n) == 1 for x in range(n))


def local_shares(p, h, s):
    norms = Counter((a*a+b*b) % p for a, b in product(range(p), repeat=2))
    e = v(p, h)
    if e == 0:
        return tuple(F(norms[(j-s) % p]*norms[(j-s-h) % p], p*(p*p-1))
                     for j in range(p))
    extra = (p*p-1)*sum(F(1, p**i) for i in range(1, e))
    normalizer = p*(p*p-1)*sum(F(1, p**i) for i in range(e+1))
    return tuple((norms[(j-s) % p]**2 + (extra-1)*(j == s % p))/normalizer
                 for j in range(p))


def expected_shares(h, s):
    by3, by5 = local_shares(3, h, s), local_shares(5, h, s)
    return tuple(by3[j % 3]*by5[j % 5] for j in range(15))


def pivot_control(chart, A, delta):
    D = gcd(A, 15)
    E = 15//D
    even_pivot = A % 2 == 0
    q = 2*A if chart == "O" and even_pivot else A
    Q = D*q
    period = E*Q

    # Coordinates r,w are those prior to imposing the mod-E progressions.
    scale_b = 2 if chart == "O" and not even_pivot else 1
    scale_c = scale_b
    offset_c = 1 if scale_c == 2 and delta % 2 == 0 else 0
    required_d_parity = 1-delta % 2 if q == 2*A else delta % 2

    direct = Counter()
    for r in range(period):
        B = scale_b*r
        if gcd(B, A) != 1:
            continue
        for w in range(period):
            c = scale_c*w+offset_c
            d, remainder = divmod(delta+B*c, A)
            if remainder or (chart == "O" and d % 2 != required_d_parity):
                continue
            if q == 2*A and c % 2 != delta % 2:
                continue
            direct[B % 15, c % 15, d % 15] += 1

    predicted = phi(Q)//phi(D)
    wanted = {(b, c, d): predicted
              for b, c, d in product(range(15), repeat=3)
              if gcd(gcd(A, b), 15) == 1 and (A*d-b*c-delta) % 15 == 0}
    assert direct == wanted

    # Independent graph congruence in every pinned residue class of the quotient.
    for b0, c0, d0 in wanted:
        d_lift = d0 % D
        if q == 2*A and d_lift % 2 != required_d_parity:
            d_lift += D
        count = 0
        for r in range(period):
            B = scale_b*r
            if B % 15 != b0 or gcd(B, q) != 1:
                continue
            for w in range(period):
                c = scale_c*w+offset_c
                if c % E == c0 % E and (B*c-A*d_lift+delta) % Q == 0:
                    assert c % 15 == c0
                    count += 1
        assert count == predicted


def pivot_tests():
    cases = (("E", 2, 1), ("E", 3, 3), ("E", 5, 5), ("E", 15, 15),
             ("O", 2, 2), ("O", 3, 1), ("O", 5, 10), ("O", 6, 3),
             ("O", 10, 10), ("O", 15, 15), ("O", 30, 30))
    for args in cases:
        pivot_control(*args)
    assert {gcd(A, 15) for _, A, _ in cases} == {1, 3, 5, 15}
    print("Joint primitive progressions passed with D = 1, 3, 5, 15.")


@lru_cache(maxsize=15)
def reduced_classes(det):
    return tuple((a, b, c, d) for a, b, c, d in product(range(15), repeat=4)
                 if gcd(gcd(a, b), 15) == 1 and (a*d-b*c) % 15 == det)


def joint_matrix_shares(h, s, chart):
    H = h//2
    J, scale = (H//2, 1) if chart == "E" else (H, 8)
    matrix_weights = Counter()
    unit_weight = F(0)
    for g in range(1, J+1):
        if J % g or (chart == "O" and g % 2 == 0):
            continue
        weight = F(1, g)
        if gcd(g, 15) == 1:
            unit_weight += weight
        for a, b, c, d in reduced_classes((J//g) % 15):
            matrix_weights[g*a % 15, g*b % 15, c, d] += weight

    zero_weights = {p: (p*p-1)*sum(F(1, p**i) for i in range(1, v(p, J)))
                    for p in (3, 5)}
    counts = [F(0)] * 15
    for matrix, observed in matrix_weights.items():
        a, b, c, d = matrix
        assert (a*d-b*c-J) % 15 == 0
        expected = unit_weight * prod(zero_weights[p] if all(x % p == 0 for x in matrix)
                                      else 1 for p in (3, 5))
        assert observed == expected
        norm = sum(x*x for x in matrix)
        counts[(s+H+scale*norm) % 15] += observed
    total = unit_weight * prod(p*(p*p-1)*sum(F(1, p**i) for i in range(v(p, J)+1))
                               for p in (3, 5))
    assert sum(counts) == total
    return tuple(x/total for x in counts)


def joint_norm_shares(h, s):
    m = prod(p**(v(p, h)+1) for p in (3, 5))
    squares = Counter(a*a % m for a in range(m))
    norms = [0] * m
    for a, a_count in squares.items():
        for b, b_count in squares.items():
            norms[(a+b) % m] += a_count*b_count
    counts = [0] * 15
    for n in range(m):
        counts[(n+s) % 15] += norms[n]*norms[(n-h) % m]
    return tuple(F(n, sum(counts)) for n in counts)


def probability_tests():
    for h, s in ((2, 26), (4, 2), (6, 2), (20, 8), (30, 2), (60, 26),
                 (150, 2), (180, 26), (450, 7), (600, 28), (900, 8)):
        expected = expected_shares(h, s)
        assert sum(expected) == 1
        assert joint_norm_shares(h, s) == joint_matrix_shares(h, s, "O") == expected
        if h % 4 == 0:
            assert joint_matrix_shares(h, s, "E") == expected
        print(f"gap {h:3}, (v3,v5)=({v(3,h)},{v(5,h)}), "
              f"mass at j=s mod 15: {expected[s % 15]}")


def native_window(left, right, L, U):
    s, t = shift(left), shift(right)
    direct = direct_cut(s, t, L, U)
    even = matrix_cut(s, t, L, U, "E")
    odd = matrix_cut(s, t, L, U, "O")
    assert not even & odd and direct == even | odd
    if (t-s) % 4 == 0:
        assert even and odd
    counts = Counter(n % 15 for n, _, _ in direct)
    shares = expected_shares(t-s, s)
    assert all(shares[j] > 0 for j in counts)
    print(f"{left}, {right}: shifts {s},{t}, window ({L},{U}], "
          f"E/O={len(even)}/{len(odd)}, residues {tuple(counts[j] for j in range(15))}")
    return direct


def native_tests():
    for left, right in (((0, 0), (0, 1)), ((0, 0), (1, 1)), ((1, 1), (1, 2)),
                        ((0, 0), (3, 1)), ((0, 2), (4, 1)), ((0, 0), (3, 3)),
                        ((0, 2), (4, 3)), ((1, 2), (1, 4)), ((3, 0), (1, 4))):
        t = shift(right)
        native_window(left, right, F(t)-F(5, 4), F(t)+F(143, 4))

    duplicate_pairs = [native_window((0, 2), label, F(27), F(28))
                       for label in ((1, 2), (3, 0))]
    assert sum(map(len, duplicate_pairs)) == 2
    assert direct_cut(26, 28, F(28), F(28)) == set()
    assert expected_shares(60, 26)[11] == 0
    assert expected_shares(180, 26)[11] == F(5, 117)
    even_atom = direct_cut(26, 206, F(205), F(206))
    assert even_atom == (matrix_cut(26, 206, F(205), F(206), "E") |
                         matrix_cut(26, 206, F(205), F(206), "O"))
    assert any(n == 206 and all(x % 3 == 0 for x in m) and any(x % 5 for x in m)
               for n, _, m in even_atom)
    odd_atom = direct_cut(2, 152, F(201), F(202))
    assert odd_atom == matrix_cut(2, 152, F(201), F(202), "O")
    assert any(n == 202 and all(x % 5 == 0 for x in m) and any(x % 3 for x in m)
               and inverse_matrix(m, chart, 75) == ((10, 10), (5, 5))
               for n, chart, m in odd_atom)
    print("Mixed singular atoms, exact cuts, and both original labels of 28 passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact replay checks execute.")
    pivot_tests()
    probability_tests()
    native_tests()
