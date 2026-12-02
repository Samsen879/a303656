#!/usr/bin/env python3
"""Exact finite controls for the ordinary A303656 determinant count."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def shift(label):
    c, d = label
    return 3**c + 5**d


def points_by_norm(bound, canonical):
    result = [[] for _ in range(bound + 1)]
    radius = isqrt(bound)
    if canonical:
        points = ((x, y) for y in range(radius + 1) for x in range(y + 1))
    else:
        points = product(range(-radius, radius + 1), repeat=2)
    for x, y in points:
        norm = x*x + y*y
        if norm <= bound:
            result[norm].append((x, y))
    return result


def to_matrix(left, right):
    x, y = left
    u, v = right
    dx, dy, sx, sy = x-u, y-v, x+u, y+v
    assert all(coordinate % 2 for coordinate in (dx, dy, sx, sy))
    return ((dx+dy)//2, (dx-dy)//2, (sy-sx)//2, (sx+sy)//2)


def direct_matrices(bound, half_gap):
    radius = isqrt(bound)
    entries = range(-radius, radius + 1)
    for a, b, c in product(entries, repeat=3):
        numerator = half_gap + b*c
        if a:
            d, remainder = divmod(numerator, a)
            choices = (d,) if not remainder else ()
        else:
            choices = entries if not numerator else ()
        for d in choices:
            if a*a+b*b+c*c+d*d <= bound and (a % 2, b % 2, c % 2, d % 2) in (
                (1, 0, 0, 1), (0, 1, 1, 0)
            ):
                yield a, b, c, d


def residue_pivots(bound, half_gap):
    for a in range(half_gap + 1, isqrt(bound) + 1):
        for scale in range(1, half_gap + 1):
            if half_gap % scale or a % scale:
                continue
            pivot = a // scale
            determinant = half_gap // scale
            if pivot % 2:
                q, step = pivot, 2
                multiplier = -determinant * pow(4, -1, q)
            else:
                q, step = 2 * pivot, 1
                multiplier = -determinant
            cap = (a - 1) // step
            for r in range(q):
                if gcd(r, q) != 1:
                    continue
                centered = r if 2*r < q else r-q
                b = scale * step * centered
                residue = (multiplier * pow(r, -1, q)) % q
                for v in range(-cap + (residue + cap) % q, cap + 1, q):
                    c = step * v
                    d, remainder = divmod(half_gap + b*c, a)
                    assert not remainder and gcd(a, b) == scale and max(abs(b), abs(c), abs(d)) < a
                    if a*a+b*b+c*c+d*d <= bound:
                        yield a, b, c, d


def compare(limit, first_label, second_label):
    s, t = shift(first_label), shift(second_label)
    gap = t - s
    assert gap > 0 and gap % 4 == 2 and limit >= t
    half_gap = gap // 2
    canonical = points_by_norm(limit - s, True)
    signed = points_by_norm(limit - s, False)
    canonical_count = sum(len(canonical[n-s]) * len(canonical[n-t]) for n in range(t, limit + 1))
    pairs = [
        (u, v)
        for n in range(t, limit + 1)
        for u, v in product(signed[n-s], signed[n-t])
    ]
    by_bijection = {to_matrix(u, v) for u, v in pairs}
    assert len(by_bijection) == len(pairs)
    bound = 2 * (limit - s - half_gap)
    matrices = set(direct_matrices(bound, half_gap))
    assert by_bijection == matrices
    large_pivots = {
        (a, b, c, d) for a, b, c, d in matrices
        if a > half_gap and max(abs(b), abs(c), abs(d)) < a
    }
    small = sum(max(map(abs, matrix)) <= half_gap for matrix in matrices)
    assert large_pivots == set(residue_pivots(bound, half_gap))
    assert len(matrices) == 8 * len(large_pivots) + small
    scales = sorted({gcd(a, b) for a, b, _, _ in large_pivots})
    print(f"X={limit:4} labels={first_label},{second_label} shifts={s},{t} "
          f"canonical={canonical_count} signed={len(pairs)} small={small} "
          f"pivots={len(large_pivots)} gcd={scales}")
    return canonical_count, len(pairs), scales


def cyclotomic_remainder(counts, prime, modulus):
    # Reduce exactly modulo Phi_{p**e}(z). Each removed monomial at the
    # highest lift may be replaced by the negative sum at its lower lifts.
    block = modulus // prime
    return [counts[r + j*block] - counts[r + (prime-1)*block]
            for j in range(prime-1) for r in range(block)]


def stationary_phase_control(prime, exponent, a, b):
    lower = prime**(exponent // 2)
    upper = prime**((exponent + 1) // 2)
    modulus = lower * upper
    assert a % prime or b % prime
    full = Counter((a*x + b*pow(x, -1, modulus)) % modulus
                   for x in range(1, modulus) if x % prime)
    reduced = Counter()
    for y in range(1, upper):
        if y % prime and (a*y*y-b) % lower == 0:
            reduced[(a*y + b*pow(y, -1, modulus)) % modulus] += lower
    assert cyclotomic_remainder(full, prime, modulus) == cyclotomic_remainder(
        reduced, prime, modulus
    )



def coefficient(modulus):
    if modulus % 2:
        return Fraction(1, modulus)
    if modulus % 4:
        return Fraction(-1, modulus)
    return Fraction(3, modulus)


def correlation_factor(gap):
    odd = gap
    twopart = 1
    while odd % 2 == 0:
        odd //= 2
        twopart *= 2
    sigma = sum(Fraction(1, d) for d in range(1, odd + 1) if odd % d == 0)
    return Fraction(abs(2 * twopart - 3), 8 * twopart) * sigma


def cycle(base, modulus):
    seen = {}
    residue = 1 % modulus
    while residue not in seen:
        seen[residue] = len(seen)
        residue = residue * base % modulus
    return list(seen)[seen[residue]:]


def collision(modulus):
    counts = Counter((u + v) % modulus for u, v in product(cycle(3, modulus), cycle(5, modulus)))
    return Fraction(sum(count**2 for count in counts.values()), sum(counts.values())**2)


def moment_controls():
    for gap in range(1, 257):
        expanded = sum(coefficient(q) for q in range(1, gap + 1) if gap % q == 0) / 8
        assert expanded == correlation_factor(gap) >= Fraction(1, 16)
    assert [correlation_factor(h) for h in (2, 4, 6, 10)] == [
        Fraction(1, 16), Fraction(5, 32), Fraction(1, 12), Fraction(3, 40)
    ]
    for d in range(1, 32, 2):
        assert collision(2*d) == collision(d)
    assert collision(21) == Fraction(2, 27)
    assert collision(3) * collision(7) == Fraction(31, 432)

    limit = 100
    shifts = [shift((c, d)) for c in range(5) for d in range(3) if shift((c, d)) <= limit]
    equal = sum(count**2 for count in Counter(shifts).values())
    direct = sum(correlation_factor(abs(s - t)) for s, t in product(shifts, repeat=2) if s != t)
    expanded = sum(
        coefficient(q) * (sum(v**2 for v in Counter(s % q for s in shifts).values()) - equal)
        for q in range(1, limit + 1)
    ) / 8
    assert shifts.count(28) == 2 and direct == expanded
    assert expanded != sum(
        correlation_factor(abs(s - t)) for s, t in product(set(shifts), repeat=2) if s != t
    )
    assert Fraction(64, 89) < Fraction(71, 96) == Fraction(13, 32) + Fraction(1, 3)
    print(f"X={limit} labels={len(shifts)} equal numerical pairs={equal} "
          f"distinct-shift main coefficient sum={direct}")
    print("PASS signed-to-canonical main coefficients, joint residues, and multiplicity-aware divisor expansion")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact controls execute")
    assert compare(4, (0, 0), (1, 0)) == (1, 4, [])
    for limit in (28, 100, 1000):
        compare(limit, (0, 0), (1, 0))
    assert compare(8, (0, 0), (1, 1)) == (0, 0, [])
    assert compare(100, (0, 0), (1, 1))[2] == [1, 3]
    assert compare(100, (1, 0), (2, 1))[2] == [1, 5]
    # Both numerical-28 labels are original witnesses, counted separately.
    assert shift((1, 2)) == shift((3, 0)) == 28
    left = compare(100, (0, 2), (1, 2))
    right = compare(100, (0, 2), (3, 0))
    assert left == right and left[0] + right[0] == 20
    # For gap 4, both parity branches occur among canonical vectors.
    for n, u, v, parity in ((6, (0, 2), (0, 0), 0), (7, (1, 2), (0, 1), 1)):
        assert sum(x*x for x in u) + shift((0, 0)) == n
        assert sum(x*x for x in v) + shift((0, 1)) == n
        assert all((x-y) % 2 == parity for x, y in zip(u, v))
    for prime, exponent in ((2, 2), (2, 5), (3, 3), (3, 4), (5, 3)):
        for a, b in ((1, 1), (1, 2), (1, prime), (prime, 1)):
            stationary_phase_control(prime, exponent, a, b)
    print("PASS endpoint, parity branches, gcd branches, original labels, and prime-power phase")
    moment_controls()


if __name__ == "__main__":
    main()
