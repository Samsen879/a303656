#!/usr/bin/env python3
"""Exact certificate for the ordinary A303656 witness-support lower limit."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from struct import iter_unpack

MODULUS_CUTOFF = 4096
ORDER_CUTOFF = 16384
PRIME_CUTOFF = 177147


def cycle(base, modulus):
    """Residues in the eventual cycle of base**e modulo modulus."""
    seen = {}
    residue = 1 % modulus
    while residue not in seen:
        seen[residue] = len(seen)
        residue = residue * base % modulus
    return list(seen)[seen[residue]:]


def local_collision(modulus):
    """Sum of squares of the exact residue probabilities."""
    left = cycle(3, modulus)
    right = cycle(5, modulus)
    # Pack indicator polynomials in base 2**16. A coefficient is at most
    # min(len(left), len(right)), so ordinary integer multiplication has no carries.
    assert min(len(left), len(right)) < 2**16
    letters_left = bytearray(2 * modulus)
    letters_right = bytearray(2 * modulus)
    for residue in left:
        letters_left[2 * residue] = 1
    for residue in right:
        letters_right[2 * residue] = 1
    multiplied = int.from_bytes(letters_left, "little") * int.from_bytes(
        letters_right, "little"
    )
    ordinary = [
        coefficient
        for coefficient, in iter_unpack("<H", multiplied.to_bytes(4 * modulus, "little"))
    ]
    counts = [ordinary[i] + ordinary[i + modulus] for i in range(modulus)]
    assert sum(counts) == len(left) * len(right)
    return Fraction(sum(value**2 for value in counts), sum(counts)**2)


def moduli_prefix():
    first = second = envelope = Fraction(0)
    for modulus in range(1, MODULUS_CUTOFF + 1):
        collision = local_collision(modulus)
        first += collision / modulus
        second += collision / modulus**2
        coprime_part = modulus
        while coprime_part % 3 == 0:
            coprime_part //= 3
        term = Fraction(1, len(cycle(3, coprime_part)))
        assert collision <= term
        envelope += term / modulus
    return first, second, envelope


def least_prime_table(limit):
    least = list(range(limit + 1))
    for prime in range(2, isqrt(limit) + 1):
        if least[prime] == prime:
            for multiple in range(prime**2, limit + 1, prime):
                if least[multiple] == multiple:
                    least[multiple] = prime
    return least


def order_at_prime(prime, least):
    order = unfactored = prime - 1
    while unfactored > 1:
        divisor = least[unfactored]
        while unfactored % divisor == 0:
            unfactored //= divisor
        while order % divisor == 0 and pow(3, order // divisor, prime) == 1:
            order //= divisor
    return order


def smooth_divisors():
    """Smooth parts of 3**n-1 and their reciprocal-divisor sums."""
    least = least_prime_table(PRIME_CUTOFF)
    smooth = [1] * (ORDER_CUTOFF + 1)
    mass = [Fraction(1)] * (ORDER_CUTOFF + 1)
    for prime in range(2, PRIME_CUTOFF + 1):
        if least[prime] != prime or prime == 3:
            continue
        order = order_at_prime(prime, least)
        if order > ORDER_CUTOFF:
            continue

        initial_power = prime
        while pow(3, order, initial_power * prime) == 1:
            initial_power *= prime
        for exponent in range(order, ORDER_CUTOFF + 1, order):
            if prime == 2:
                # v2(3**n-1) is 1 for odd n and 2 + v2(n) for even n.
                power = 2 if exponent % 2 else 4 * (exponent & -exponent)
            else:
                quotient = exponent // order
                power = initial_power
                while quotient % prime == 0:
                    quotient //= prime
                    power *= prime
            smooth[exponent] *= power
            mass[exponent] *= Fraction(prime * power - 1, (prime - 1) * power)
    return smooth, mass


def by_order():
    smooth, mass = smooth_divisors()
    exact_order_mass = mass.copy()
    smooth_sum = residual_bound = Fraction(0)
    residual_thresholds = [1]
    while residual_thresholds[-1] < 3**ORDER_CUTOFF:
        residual_thresholds.append(residual_thresholds[-1] * (PRIME_CUTOFF + 1))

    power_of_three = 1
    max_factor_count = 0
    for exponent in range(1, ORDER_CUTOFF + 1):
        power_of_three *= 3
        residual, remainder = divmod(power_of_three - 1, smooth[exponent])
        assert remainder == 0
        factor_count = bisect_right(residual_thresholds, residual) - 1
        assert 0 <= factor_count < PRIME_CUTOFF
        max_factor_count = max(max_factor_count, factor_count)
        residual_bound += mass[exponent] * Fraction(
            factor_count, exponent * (PRIME_CUTOFF - factor_count)
        )

        current = exact_order_mass[exponent]
        assert current >= 0
        smooth_sum += current / exponent
        for multiple in range(2 * exponent, ORDER_CUTOFF + 1, exponent):
            exact_order_mass[multiple] -= current

    # Dyadic summation of the analytic reciprocal-divisor product bound.
    binary_exponent = ORDER_CUTOFF.bit_length() - 1
    assert ORDER_CUTOFF == 2**binary_exponent and ORDER_CUTOFF >= 4096
    high_order_bound = (
        Fraction(77, 24)
        * (14 + Fraction(21, 5) * (2 * binary_exponent + 6))
        / ORDER_CUTOFF
    )
    return smooth_sum, residual_bound, high_order_bound, max_factor_count, exact_order_mass


def controls(exact_order_mass):
    for modulus in range(1, 33):
        counts = Counter(
            (left + right) % modulus
            for left, right in product(cycle(3, modulus), cycle(5, modulus))
        )
        reference = Fraction(sum(value**2 for value in counts.values()), sum(counts.values())**2)
        assert local_collision(modulus) == reference
    assert local_collision(21) == Fraction(2, 27)
    assert local_collision(3) * local_collision(7) == Fraction(31, 432)

    for exponent in range(1, 9):
        integer = 3**exponent - 1
        expected = sum(
            Fraction(1, q) for q in range(1, integer + 1)
            if integer % q == 0 and len(cycle(3, q)) == exponent
        )
        assert exact_order_mass[exponent] == expected

    # Original labelled shifts, including both labels having numerical shift 28.
    limit = 28
    labels = {(c, d): 3**c + 5**d for c in range(4) for d in range(3)}
    labels = {label: shift for label, shift in labels.items() if shift <= limit}
    assert len(labels) == 9
    assert {label for label in labels if labels[label] == 28} == {(1, 2), (3, 0)}
    equal_pairs = sum(value**2 for value in Counter(labels.values()).values())
    assert equal_pairs == 11
    direct_sum = Fraction(0)
    for left, right in product(labels.values(), repeat=2):
        gap = abs(left - right)
        if gap:
            direct_sum += sum(Fraction(1, d) for d in range(1, gap + 1) if gap % d == 0)
    expanded_sum = sum(
        Fraction(
            sum(value**2 for value in Counter(s % d for s in labels.values()).values())
            - equal_pairs,
            d
        )
        for d in range(1, limit + 1)
    )
    assert direct_sum == expanded_sum == Fraction(15861269, 120120)

    # Check the disk/line bound on all sorted-square pairs from these labels.
    points = [(a, b) for b in range(isqrt(limit) + 1) for a in range(b + 1)
              if a*a + b*b <= limit]
    for left, right in product(labels.values(), repeat=2):
        gap = right - left
        if gap == 0:
            continue
        line_points = Counter()
        for (a, b), (c, d) in product(points, repeat=2):
            n = a*a + b*b + left
            if n > limit or n != c*c + d*d + right:
                continue
            dx, dy = a - c, b - d
            scale = gcd(dx, dy)
            assert scale > 0 and gap % scale == 0 and dx*dx + dy*dy <= limit
            v, w = dx // scale, dy // scale
            assert v*(a+c) + w*(b+d) == gap // scale
            assert (a+c-dx) % 2 == (b+d-dy) % 2 == 0
            line_points[scale, v, w] += 1
        for (_, v, w), count in line_points.items():
            assert count <= 1 + isqrt(limit // (v*v + w*w))


def display(value):
    """A decimal enclosure, rounded only with integer arithmetic."""
    units = 10**12
    whole, remainder = divmod(value.numerator * units, value.denominator)

    def decimal(number):
        return f"{number // units}.{number % units:012d}"

    return f"[{decimal(whole)}, {decimal(whole + bool(remainder))}]"


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact controls execute")
    first, second, envelope = moduli_prefix()
    smooth, residual, high, max_factors, masses = by_order()
    controls(masses)

    tail = Fraction(3, 2) * (smooth + residual + high) - envelope
    first_upper = first + tail
    second_upper = second + tail / (MODULUS_CUTOFF + 1)
    correlation_bound = 2 * first_upper + second_upper

    pi_lower = 4 * sum(
        Fraction((-1)**k, (2*k + 1) * divisor**(2*k + 1))
        for divisor in (2, 3) for k in range(12)
    )
    zeta_lower = sum(Fraction(1, n*n) for n in range(1, 129)) + Fraction(1, 129)
    certified_lower = pi_lower * zeta_lower / (64 * correlation_bound)

    assert 0 < tail < Fraction(88146, 10**6)
    assert first_upper < Fraction(23156, 10000)
    assert correlation_bound < Fraction(60126, 10000)
    assert certified_lower > Fraction(13429, 10**6)

    print(f"modulus cutoff {MODULUS_CUTOFF}")
    print(f"order cutoff {ORDER_CUTOFF}")
    print(f"prime cutoff {PRIME_CUTOFF}")
    print(f"maximum possible number of residual prime factors {max_factors}")
    print(f"K1 prefix {display(first)}")
    print(f"K2 prefix {display(second)}")
    print(f"order envelope prefix {display(envelope)}")
    print(f"smooth sum {display(smooth)}")
    print(f"low-order residual upper bound {display(residual)}")
    print(f"high-order upper bound {high} {display(high)}")
    print(f"K1 tail upper bound {display(tail)}")
    print(f"K1 upper bound {display(first_upper)}")
    print(f"K2 upper bound {display(second_upper)}")
    print(f"2*K1+K2 upper bound {display(correlation_bound)}")
    print(f"support lower certificate {display(certified_lower)}")
    print("support lower certificate exceeds 13429/1000000")
    print("PASS local mass, joint CRT control, order mass, repeated labels, and parity geometry")


if __name__ == "__main__":
    main()
