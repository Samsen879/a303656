"""Dyadic prime-support Rankin bound for the physical q=20 gaps."""

from fractions import Fraction as F
from math import isqrt

PRIME_BIN_LIMIT = 20
RATIO = F(23, 40)
# Number of primes p>=7 in [2^j, 2^(j+1)), for j=2,...,19.
CONTROL_COUNTS = (1, 2, 5, 7, 13, 23, 43, 75, 137, 255, 464, 872, 1612, 3030,
                  5709, 10749, 20390, 38635)
CUT_POWER = 255
FAR_CAP = F(1, 2**27)


def dyadic_prime_counts(limit):
    """Exact half-open dyadic bin capacities with the head primes removed."""
    stop = 2**limit
    flags = bytearray(b"\1") * stop
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(stop - 1) + 1):
        if flags[p]:
            first = p * p
            flags[first:stop:p] = bytes(1 + (stop - 1 - first) // p)
    return tuple(sum(flags[max(7, 2**j):2**(j+1)]) for j in range(2, limit))


def fractional_support(gap_bits, counts, ratio=RATIO):
    """Upper value with a bit budget, bounded bins, and an unbounded last bin."""
    assert gap_bits >= 0 and 0 < ratio < 1 and all(c >= 0 for c in counts)
    left = gap_bits
    value = F(0)
    for j, count in enumerate(counts, 2):
        paid = min(left, j * count)
        value += F(paid, j) * ratio**j
        left -= paid
    last = len(counts) + 2
    return value + F(left, last) * ratio**last


def dual_support(gap_bits, counts, pivot, ratio=RATIO):
    """Dual upper value for a positive bit price taken at a given bin."""
    assert 2 <= pivot <= len(counts) + 2
    price = ratio**pivot / pivot
    return gap_bits * price + sum(count * max(F(0), ratio**j - price * j)
                                  for j, count in enumerate(counts, 2))


def q20_split():
    counts = dyadic_prime_counts(PRIME_BIN_LIMIT)
    assert counts == CONTROL_COUNTS
    assert (2 * RATIO)**5 > 2
    for prime, x in ((2, F(3, 5)), (3, F(9, 20)), (5, F(3, 10))):
        assert prime**4 * x**5 > 1
    assert F(5, 2)*F(20, 11)*F(10, 7) < 8 and 7**4 > 4**5
    bits = 2**21 - 1
    volume = sum(j * count for j, count in enumerate(counts, 2))
    assert volume == 1465580 < bits
    support = fractional_support(bits, counts)
    assert support == dual_support(bits, counts, PRIME_BIN_LIMIT)
    log_bound = 3 + F(7, 4) * support
    assert log_bound < 24
    assert CUT_POWER % 5 == 0 and F(2**24, 2**(CUT_POWER//5)) == FAR_CAP
    return log_bound, (CUT_POWER, FAR_CAP)


def support_controls():
    # Trial division checks the small sieve bins independently.
    for j, count in enumerate(dyadic_prime_counts(12), 2):
        assert count == sum(all(n % d for d in range(2, isqrt(n) + 1))
                            for n in range(max(7, 2**j), 2**(j+1)))
    # Saturation and nonsaturation cases. Extra large bins use remaining bits.
    counts = (1, 2)
    assert fractional_support(0, counts) == 0
    assert fractional_support(1, counts) == RATIO**2/2 == dual_support(1, counts, 2)
    assert fractional_support(5, counts) == RATIO**2 + RATIO**3 == dual_support(5, counts, 3)
    assert fractional_support(12, counts) == RATIO**2 + 2*RATIO**3 + RATIO**4

    # A native class-8 active pair has a prime strictly above the final bounded bin.
    left, right = 3 + 5**2, 3 + 5**24
    h = right - left
    small = (7, 11, 13, 17)  # all absent, so head-only or small-bin absence cannot decide the tail
    p = 12207031
    factors = (2, 3, 5, 23, 67, 5281, p)
    assert all(h % r for r in small)
    assert p > 2**PRIME_BIN_LIMIT and h % p == 0
    assert sum(r.bit_length()-1 for r in factors) <= h.bit_length()-1
    assert sum(F(1, r) for r in factors if r > 2**PRIME_BIN_LIMIT) == F(1, p)
