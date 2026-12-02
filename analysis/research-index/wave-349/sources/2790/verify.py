"""Exact two-adic, joint pivot, and native-window controls for the mod-60 theorem."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt

from chart_controls import direct_cut, matrix_cut, shift


def valuation(n, p):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def two_part(h):
    v = valuation(h, 2)
    assert v >= 1
    if v == 1:
        return F(1, 32), F(0), F(1, 32), F(0)
    if v == 2:
        return F(1, 32), F(1, 8), F(0), F(0)
    return F(1, 16)-F(3, 8*2**v), F(1, 8), F(1, 16), F(0)


def scalar_two(h):
    v = valuation(h, 2)
    return F(abs(2**(v+1)-3), 8*2**v)


def local_share(p, h, rho):
    norms = (1, 4, 4) if p == 3 else (9, 4, 4, 4, 4)
    e = valuation(h, p)
    normalizer = p*(p*p-1)*sum(F(1, p**i) for i in range(e+1))
    count = norms[rho % p]*norms[(rho+h) % p]
    if e and rho % p == 0:
        count += (p*p-1)*sum(F(1, p**i) for i in range(1, e))-1
    return count/normalizer


@lru_cache(maxsize=4)
def norm_residues(modulus):
    squares = Counter(x*x % modulus for x in range(modulus))
    counts = [0]*modulus
    for a, na in squares.items():
        for b, nb in squares.items():
            counts[(a+b) % modulus] += na*nb
    assert sum(counts) == modulus**2
    return counts


def lifted_norm_counts(h, lift_modulus, read_modulus):
    assert lift_modulus % read_modulus == 0
    norms = norm_residues(lift_modulus)
    result = [0]*read_modulus
    for k, count in enumerate(norms):
        result[k % read_modulus] += count*norms[(k+h) % lift_modulus]
    return tuple(F(n, lift_modulus**3) for n in result)


def small_lifts():
    naive = lifted_norm_counts(4, 4, 4)
    actual = lifted_norm_counts(4, 8, 4)
    assert naive[2] == F(1, 4) and actual[2] == 0
    print("Gap 4, k=2 mod 4: normalized count 1/4 at modulus 4 and zero at modulus 8.")

    for v in range(1, 9):
        for odd in (1, 3, 15):
            h = 2**v*odd
            theory = two_part(h)
            assert sum(theory) == scalar_two(h)
            for depth in (v+1, v+2):
                assert lifted_norm_counts(h, 2**depth, 4) == tuple(8*x for x in theory)
            if v >= 2:
                assert theory == (scalar_two(h//4)/4,
                                  scalar_two(h)-scalar_two(h//2)/2,
                                  scalar_two(h//2)/2-scalar_two(h//4)/4, 0)
        print(f"v2={v}: canonical coefficients per odd divisor factor "
              + " ".join(map(str, theory)))

    for h in (2, 4, 8, 30, 180, 600):
        lift = 2**(valuation(h, 2)+1)*3**(valuation(h, 3)+1)*5**(valuation(h, 5)+1)
        mass = lifted_norm_counts(h, lift, 60)
        expected = tuple(two_part(h)[k % 4]*local_share(3, h, k)*local_share(5, h, k)
                         for k in range(60))
        assert tuple(x/sum(mass) for x in mass) == tuple(x/sum(expected) for x in expected)
        print(f"Gap {h}: simultaneous lift modulus {lift} verified all 60 masses.")


def phi(n):
    return sum(gcd(x, n) == 1 for x in range(n))


def pivot_case(A, delta):
    """Direct primitive graphs for H odd and all entries modulo 4*15."""
    assert delta % 2 == 1
    D = gcd(A, 15)
    E = 15//D
    odd_pivot = A % 2 == 1
    Q = D*A if odd_pivot else 4*D*A
    # The progression period gives integer changes of d divisible by 60.
    period = (2 if odd_pivot else 1)*E*Q
    scale = 2 if odd_pivot else 1
    direct = Counter()
    for r in range(period):
        B = scale*r
        if gcd(B, A) != 1:
            continue
        for w in range(period):
            c = scale*w
            d, remainder = divmod(delta+B*c, A)
            if remainder or d % 2 != A % 2:
                continue
            direct[B % 60, c % 60, d % 60] += 1

    count_per_class = phi(Q)//phi(D if odd_pivot else 4*D)
    allowed = {
        (b, c, d): count_per_class
        for b, c, d in product(range(60), repeat=3)
        if b % 2 == c % 2 == 1-A % 2 and d % 2 == A % 2
        and gcd(gcd(A, b), 15) == 1 and (A*d-b*c-delta) % 60 == 0
    }
    assert direct == allowed

    # Rebuild the pin-lift graph directly from each legal complete first coordinate.
    for b0, c0, d0 in list(allowed)[:4]:
        congruence = D if odd_pivot else 4*D
        d_lift = d0 % congruence
        count = 0
        for r in range(period):
            B = scale*r
            if B % 60 != b0 or gcd(B, A) != 1:
                continue
            for w in range(period):
                c = scale*w
                if c % (4*E if odd_pivot else E) != c0 % (4*E if odd_pivot else E):
                    continue
                if (B*c-A*d_lift+delta) % Q == 0:
                    assert c % 60 == c0
                    count += 1
        assert count == count_per_class


def pivot_tests():
    for A, delta in ((7, 1), (3, 9), (5, 5), (15, 45), (2, 15), (6, 3), (10, 5), (30, 15)):
        pivot_case(A, delta)
    print("Both pivot parities with D=1,3,5,15 checked in one mod-60 chart count.")

    for H, g in ((1, 1), (3, 1), (15, 3), (45, 5), (75, 25)):
        assert H % g == 0
        for s in (2, 4):
            classes = Counter()
            for A, B, c, d in product(range(4), repeat=4):
                if A % 2 != d % 2 or B % 2 != c % 2 or A % 2 == B % 2:
                    continue
                if (A*d-B*c-H//g) % 4:
                    continue
                m = g*A, g*B, c, d
                norm = sum(x*x for x in m) % 8
                n = (s+H+norm//2) % 4
                classes[n, A % 2] += 1
            t = s+2*H
            expected = {(s % 4, 0): 4, (s % 4, 1): 4, (t % 4, 0): 4, (t % 4, 1): 4}
            assert classes == expected
    print("Both supported represented classes have 8 of the 16 mod-4 matrix classes.")


def canonical_norms(bound):
    counts = [0]*(bound+1)
    signed = [0]*(bound+1)
    for b in range(isqrt(bound)+1):
        for a in range(b+1):
            n = a*a+b*b
            if n <= bound:
                counts[n] += 1
                signed[n] += 1 if b == 0 else 4 if a == 0 or a == b else 8
    direct = Counter(a*a+b*b for a, b in product(range(-isqrt(bound), isqrt(bound)+1), repeat=2))
    assert signed == [direct[n] for n in range(bound+1)]
    for n in range(bound//2+1):
        assert counts[2*n] == counts[n]
    return counts


def physical_terms(s, t, lo, hi, counts, stride=1, read_modulus=15):
    result = [0]*read_modulus
    for n in range(lo.__floor__()+1, hi.__floor__()+1):
        if n < max(s, t) or (n-max(s, t)) % stride:
            continue
        result[(n-max(s, t)) % read_modulus] += counts[n-s]*counts[n-t]
    return tuple(result)


def scaled_terms(gap, lo, hi, scale, counts):
    return tuple(sum(counts[k+gap]*counts[k]
                     for k in range(max(0, lo.__floor__()+1), hi.__floor__()+1)
                     if scale*k % 15 == j) for j in range(15))


def check_native(left, right, lower, upper, counts):
    s, t = shift(left), shift(right)
    h = t-s
    assert h > 0
    v = valuation(h, 2)
    actual = physical_terms(s, t, lower, upper, counts, read_modulus=60)
    assert actual == physical_terms(t, s, lower, upper, counts, read_modulus=60)
    direct = direct_cut(s, t, lower, upper)
    charts = matrix_cut(s, t, lower, upper, "E") | matrix_cut(s, t, lower, upper, "O")
    assert charts == direct
    assert tuple(sum((n-t) % 60 == k for n, _, _ in charts) for k in range(60)) == actual
    assert all(two_part(h)[k % 4] > 0 and local_share(3, h, k) > 0 and local_share(5, h, k) > 0
               for k, value in enumerate(actual) if value)
    for scale in (2, 4):
        if h % scale == 0:
            original = physical_terms(s, t, lower, upper, counts, stride=scale)
            reduced = scaled_terms(h//scale, (lower-t)/scale, (upper-t)/scale, scale, counts)
            assert original == reduced
            for k in range(15):
                for p in (3, 5):
                    assert local_share(p, h, k) == local_share(p, h//scale, pow(scale, -1, p)*k)
    if v == 1:
        assert not any(actual[1::2])
    print(f"Labels {left}, {right}, shifts {s},{t}, cut ({lower},{upper}]: "
          f"canon. counts by (n-t) mod 4 = {tuple(sum(actual[k::4]) for k in range(4))}")
    return actual


def native_tests():
    r = canonical_norms(800)
    # Native gaps 2, 4, 8, 16, 32 and mixed odd-adic cases 60, 180, 600.
    for left, right in (((0, 2), (1, 2)), ((1, 0), (1, 1)), ((0, 0), (0, 1)), ((0, 0), (2, 0)),
                        ((2, 0), (0, 2)), ((0, 0), (2, 2)), ((0, 2), (4, 1)),
                        ((0, 2), (4, 3)), ((1, 2), (1, 4))):
        t = shift(right)
        check_native(left, right, F(t)-F(5, 4), F(t)+F(143, 4), r)
    pairs = [check_native((0, 2), label, F(27), F(28), r) for label in ((1, 2), (3, 0))]
    assert sum(map(sum, pairs)) == 2
    assert not any(physical_terms(26, 28, F(28), F(28), r))
    for gap in (1, 3, 15, 45):
        lo, hi = F(-3, 4), F(121, 4)
        direct = scaled_terms(gap, lo, hi, 1, r)
        double = physical_terms(0, 2*gap, 2*lo+2*gap, 2*hi+2*gap, r)
        assert all(direct[k] == double[2*k % 15] for k in range(15))
    print("Both shift-28 labels, ordered reversal, exact halving cuts, and odd-gap doubling passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    small_lifts()
    pivot_tests()
    native_tests()
