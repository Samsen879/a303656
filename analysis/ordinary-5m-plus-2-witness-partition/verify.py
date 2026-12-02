#!/usr/bin/env python3
"""Exact witness partition for the ordinary inputs 5**m + 2, m == 1 mod 6."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt, prod


CLASSES = ("odd c", "odd 3-valuation", "closed boundary",
           "c=0 interior", "positive even c / odd d", "positive even c / even d")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_m(m):
    require(m >= 1 and m % 6 == 1, "require m >= 1 and m == 1 mod 6")


def feasible_shifts(value):
    """For an odd input, list every shift with positive residual."""
    c, power3 = 0, 1
    while power3+1 < value:
        d, power5 = 0, 1
        while power3+power5 < value:
            yield c, d, value-power3-power5
            d, power5 = d+1, 5*power5
        c, power3 = c+1, 3*power3


def valuation_three(value):
    require(value > 0, "valuation requires positive residual")
    exponent = 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent


def partition(c, d, residual, m):
    """Return the unique class of a feasible exponent pair."""
    if c % 2:
        return "odd c"
    if c and d % 2 == 0 and valuation_three(residual) % 2:
        return "odd 3-valuation"
    if d in (0, m):
        return "closed boundary"
    if c == 0:
        return "c=0 interior"
    if d % 2:
        return "positive even c / odd d"
    return "positive even c / even d"


def lift_log(target, label, modulus):
    """Lift 25**label == target modulo 3*modulus by one ternary digit."""
    difference = target-pow(25, label, 9*modulus)
    require(difference % (3*modulus) == 0, "invalid lift seed")
    digit = 2*(difference//(3*modulus)) % 3
    return label+digit*modulus, 3*modulus


def class_count(length, label, modulus):
    return max(0, 1+(length-1-label)//modulus)


def even_valuation_labels(target, length):
    """Count t in [0,length) with even v_3(target - 25**t), with an exact tail."""
    require(length >= 0 and target % 3 == 1, "invalid even-exponent row")
    if length == 0:
        return 0, 0
    require(target > 25**(length-1), "the row must have positive residuals")
    pairs, power = 0, 1
    while power < length:
        pairs, power = pairs+1, 9*power

    result = 0
    label, modulus = 0, 1
    for _ in range(pairs):
        label, modulus = lift_log(target, label, modulus)
        at_even_depth = class_count(length, label, modulus)
        label, modulus = lift_log(target, label, modulus)
        result += at_even_depth-class_count(length, label, modulus)
    require(modulus >= length, "at most one unprocessed label")
    if label < length:
        result += int(valuation_three(target-25**label) % 2 == 0)
    return result, pairs


def square_pairs(residual):
    """Exact terminal enumeration of the canonical square pairs."""
    for a in range(isqrt(residual//2)+1):
        b = isqrt(residual-a*a)
        if a*a+b*b == residual:
            yield a, b


def gaussian_multiply(left, right):
    a, b = left
    c, d = right
    return a*c-b*d, a*d+b*c


def gaussian_power(base, exponent):
    result = (1, 0)
    while exponent:
        if exponent % 2:
            result = gaussian_multiply(result, base)
        base = gaussian_multiply(base, base)
        exponent //= 2
    return result


def boundary_pairs(m, d):
    if d == m:
        yield 0, 1
    else:
        for k in range((m+1)//2):
            a, b = gaussian_multiply(gaussian_power((2, 1), k),
                                     gaussian_power((2, -1), m-k))
            yield tuple(sorted((abs(a), abs(b))))


def witnesses_from_partition(m):
    validate_m(m)
    for c, d, residual in feasible_shifts(5**m+2):
        classification = partition(c, d, residual, m)
        if classification in CLASSES[:2]:
            continue
        if classification == "closed boundary":
            require(c == 0, "closed boundary contains only c=0")
            for a, b in boundary_pairs(m, d):
                yield a, b, c, d
            continue
        scale = 1
        if classification == "positive even c / even d":
            scale = 3**(valuation_three(residual)//2)
        for a, b in square_pairs(residual//(scale*scale)):
            yield scale*a, scale*b, c, d


def odd_residual_norm_count(residual):
    """Independent exact Gaussian count from trial factorization."""
    require(residual > 0 and residual % 2, "expected positive odd residual")
    n = residual
    factors = []
    p = 3
    while p*p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            factors.append((p, exponent))
        p += 2
    if n > 1:
        factors.append((n, 1))
    if any(p % 4 == 3 and exponent % 2 for p, exponent in factors):
        return 0
    unit_orbits = prod(exponent+1 for p, exponent in factors if p % 4 == 1)
    fixed = int(all(exponent % 2 == 0 for _, exponent in factors))
    return (unit_orbits+fixed)//2


def direct_witnesses(value):
    """Independent direct check from the public four-label definition."""
    for d in range(value.bit_length()+1):
        power5 = 5**d
        if power5 >= value:
            break
        for c in range(value.bit_length()+1):
            residual = value-power5-3**c
            if residual <= 0:
                break
            for a in range(isqrt(residual)+1):
                square = residual-a*a
                b = isqrt(square)
                if a <= b and b*b == square:
                    yield a, b, c, d


def normalized_report(m):
    validate_m(m)
    value = 5**m+2
    positions = Counter()
    witness_counts = Counter()
    rows = defaultdict(list)
    for c, d, residual in feasible_shifts(value):
        key = partition(c, d, residual, m)
        positions[key] += 1
        count = odd_residual_norm_count(residual)
        require(key not in CLASSES[:2] or count == 0, "veto rejected an actual witness")
        witness_counts[key] += count
        if c > 0 and c % 2 == 0 and d % 2 == 0:
            rows[c].append((d//2, key))
    for c, row in rows.items():
        length = len(row)
        require([t for t, _ in row] == list(range(length)), "even exponent row is a prefix")
        target = value-3**c
        survival, pairs = even_valuation_labels(target, length)
        require(survival == sum(key == CLASSES[-1] for _, key in row),
                "exact ternary class count")
        require(abs(survival-Fraction(length, 4)) <= 2*pairs+1, "finite row error bound")
    return tuple(positions[key] for key in CLASSES), tuple(witness_counts[key] for key in CLASSES)


def controls():
    fixture = {
        1: ((1, 0, 2, 0, 0, 0), (0, 0, 2, 0, 0, 0)),
        7: ((35, 15, 2, 6, 15, 5), (0, 0, 5, 3, 9, 6)),
        13: ((129, 54, 2, 12, 54, 9), (0, 0, 8, 23, 35, 6)),
    }
    print("Class order:", " | ".join(CLASSES))
    for m, expected in fixture.items():
        value = 5**m+2
        positions, witness_counts = normalized_report(m)
        require((positions, witness_counts) == expected, "finite partition fixture")
        actual = list(witnesses_from_partition(m))
        require(len(actual) == len(set(actual)) == sum(witness_counts),
                "witness generation versus independent counts")
        require(set(actual) == set(direct_witnesses(value)), "complete literal replay")
        require(sum(witness_counts) >= (m+1)//2+1+int(m > 1), "closed-form witnesses")
        if m > 1:
            require((1, 2*5**((m-1)//2), 0, m-1) in actual, "additional boundary-column witness")
        print(f"PASS m={m}, N={value}: {sum(positions)} shifts, {sum(witness_counts)} witnesses")
        print(f"  shifts {positions}, witnesses {witness_counts}")

    r = 5**13+2-3**2-5**8
    require(r == 1220312493 and valuation_three(r) == 3
            and partition(2, 8, r, 13) == CLASSES[1], "mod-9 survivor rejected at depth three")
    r = 5**7+2-3**2-5**2
    require(r == 78093 and valuation_three(r) == 2
            and 46**2+81**2 == r//9 and (138, 243, 2, 2) in set(witnesses_from_partition(7)),
            "even-depth witness survives via forced common factor")
    r = 5**7+2-3**2-5
    require(r == 78113 and r % 7 == 0 and r % 49 != 0
            and partition(2, 1, r, 7) == CLASSES[-2]
            and odd_residual_norm_count(r) == 0, "independent obstruction outside the cover")
    print("PASS native v3=3 veto, v3=2 square witness, and a 7-adic obstruction outside the cover")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m", type=int, help="evaluate another m in the proved family")
    args = parser.parse_args()
    if args.m is None:
        controls()
    else:
        positions, counts = normalized_report(args.m)
        print("Class order:", " | ".join(CLASSES))
        print(f"N={5**args.m+2}, shifts={positions}, witnesses={counts}, total={sum(counts)}")


if __name__ == "__main__":
    main()
