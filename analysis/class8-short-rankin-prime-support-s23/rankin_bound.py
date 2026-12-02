"""An exact short Rankin split for gaps on the physical q=23 block."""

from fractions import Fraction
from math import isqrt, prod

BLOCK = 23
PRIME_SPLIT_POWER = 21
CUTOFF_POWER = 560
FAR_RECIPROCAL = Fraction(1, 2**28)


def coprime_six_through(n):
    """Count positive integers <= n in classes 1 and 5 modulo 6."""
    return (n + 5) // 6 + (n + 1) // 6


def dyadic_count(j):
    lo, hi = 2**j, 2**(j + 1)
    count = coprime_six_through(hi - 1) - coprime_six_through(lo - 1)
    return count - int(lo <= 5 < hi)


def rankin_log_budget():
    """An upper bound for log2 of the Euler product at alpha=1/8."""
    ratio = Fraction(6, 11)
    assert (2 * ratio)**8 > 2
    # Head prime factors: their product is <= (9/4)(5/3)(4/3)=5<8.
    for prime, x, factor in (
        (2, Fraction(5, 9), Fraction(9, 4)),
        (3, Fraction(2, 5), Fraction(5, 3)),
        (5, Fraction(1, 4), Fraction(4, 3)),
    ):
        assert prime**7 * x**8 > 1 and 1 / (1 - x) == factor
    assert 7**7 > 5**8
    # For p>=7, x=p^(-7/8)<1/5 and -log2(1-x)<15*x/8.
    below = sum(dyadic_count(j) * ratio**j for j in range(2, PRIME_SPLIT_POWER))
    volume = (2**(BLOCK + 1) - 1) // PRIME_SPLIT_POWER
    above = volume * ratio**PRIME_SPLIT_POWER
    return below, above, 3 + Fraction(15, 8) * (below + above)


def short_split():
    _, _, log_bound = rankin_log_budget()
    assert log_bound < 42
    assert CUTOFF_POWER % 8 == 0
    assert Fraction(2**42, 2**(CUTOFF_POWER // 8)) == FAR_RECIPROCAL
    return CUTOFF_POWER, FAR_RECIPROCAL


def labelled_controls():
    from pair_input import kernel_numerator
    from transfer_input import CLASS, phase_tag

    for j in range(2, 10):
        assert dyadic_count(j) == sum(n >= 7 and n % 6 in (1, 5)
                                      for n in range(2**j, 2**(j + 1)))
    # Large-prime negative control for discarding p>=2^21 from the support.
    low, high = 3 + 5**2, 3 + 5**24
    h = high - low
    prime = 12207031
    factors = ((2, 3), (3, 1), (5, 2), (23, 1), (67, 1), (5281, 1), (prime, 1))
    assert prod(p**e for p, e in factors) == h and prime > 2**PRIME_SPLIT_POWER
    assert all(all(p % d for d in range(2, isqrt(p) + 1)) for p, _ in factors)
    assert phase_tag(1, 2) == phase_tag(1, 24) == low % 120 == high % 120 == 28
    assert kernel_numerator(0, 0, 0, CLASS, low % 120, high % 120) > 0
    small_divisors, all_divisors = [1], [1]
    for p, e in factors:
        all_divisors = [d * p**k for d in all_divisors for k in range(e + 1)]
        if p < 2**PRIME_SPLIT_POWER:
            small_divisors = [d * p**k for d in small_divisors for k in range(e + 1)]
    assert set(all_divisors) - set(small_divisors) == {prime * d for d in small_divisors}
    reciprocal = lambda ds: sum(Fraction(1, d) for d in ds if d > 2**PRIME_SPLIT_POWER)
    assert reciprocal(all_divisors) - reciprocal(small_divisors) >= Fraction(1, prime)

    # Literal initial and dyadic availability for the same active native pair.
    X = high + Fraction(7, 4)
    u0, u1 = X // 1, (2 * X) // 1
    for L, U, expected in ((0, u0, 1), (u0, u1, u1 - u0)):
        assert high < U and U > L
        assert max(0, U - high) - max(0, L - high) == expected
    assert u1 == 2 * u0 + 1
    # The strict divisor tail excludes its cutoff. Equal labels use repeats.
    assert (1 + 5**2) - (3**2 + 1) == 16
    assert not [d for d in (1, 2, 4, 8, 16) if d > 16]
    assert 3**3 + 1 == 3 + 5**2 == 28
    assert phase_tag(3, 0) != phase_tag(1, 2)
