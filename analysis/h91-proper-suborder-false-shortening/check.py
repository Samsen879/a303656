#!/usr/bin/env python3
"""Replay the frozen oriented H91 residue certificate on the three old orders."""

from math import gcd, isqrt


J = 136817663614266234600099
N = 14859089425478202632110960
TWICE_PERIOD = 398053948983179311191600000


def exact_support(modulus, base, order, prime_divisors):
    """Keep full powers of primes where the base has exact order modulo p."""
    assert pow(base, order, modulus) == 1
    difference_product = 1
    unfactored = order
    for p in prime_divisors:
        assert p >= 2 and all(p % k for k in range(2, isqrt(p) + 1))
        assert unfactored % p == 0
        while unfactored % p == 0:
            unfactored //= p
        difference_product = (
            difference_product * (pow(base, order // p, modulus) - 1) % modulus
        )
    assert unfactored == 1
    dropped = gcd(modulus, pow(difference_product, modulus.bit_length(), modulus))
    selected = modulus // dropped
    assert gcd(dropped, selected) == 1
    return selected, dropped


def polynomial(z, modulus):
    result = 0
    for coefficient in (1, 356, 49286, 356, 1):
        result = (result * z + coefficient) % modulus
    return result


def replay():
    assert 7969**2 - 10 * 2520**2 == 31**2
    x, y = 1, 0
    for _ in range(10):
        x, y = 3 * x + 10 * y, x + 3 * y
    assert (x, y) == (39480499, 12484830)
    for m, primes, bits, literal_same, root_support in (
        (99, (3, 11), (788, 78), True, 199),
        (1575, (3, 5, 7), (9445, 4328), False, 1),
        (1845, (3, 5, 41), (12593, 3541), True, 1),
    ):
        x, y = 1, 0
        for _ in range(5 * m // 3):
            x, y = 3 * x + 10 * y, x + 3 * y
        assert x * x - 10 * y * y == -1 and TWICE_PERIOD % m == 0
        q = 4 * x * x + 3
        assert q % 3 == 0 and gcd(q // 3, 2 * 3 * 5 * 31) == 1
        modulus = q // 3
        s = -20 * y % modulus
        assert (s * s - 10) % modulus == 0
        a = (7969 + 2520 * s) * pow(31, -1, modulus) % modulus
        b = (39480499 + 12484830 * s) % modulus
        selected, dropped = exact_support(modulus, b, m, primes)
        assert (selected.bit_length(), dropped.bit_length()) == bits
        assert all(gcd(selected, pow(b, m // p, selected) - 1) == 1 for p in primes)

        anchor = pow(a, 2 * J, modulus)
        z = anchor * pow(b, 2 * N, modulus) % modulus
        assert z == anchor * pow(b, 2 * (N % m), modulus) % modulus
        assert z == anchor * pow(b, 2 * N + TWICE_PERIOD, modulus) % modulus
        h = m // 3
        assert gcd(selected, pow(b, 2 * h, selected) - 1) == 1
        short = anchor * pow(b, 2 * (N % h), modulus) % modulus
        assert gcd(selected, z - short) == (selected if literal_same else 1)
        assert literal_same == (N % m < h)
        word = polynomial(z, modulus)
        v2 = (z + pow(z, -1, modulus) - 2) * pow(40, -1, modulus) % modulus
        assert word == 400 * z**2 * (4 * v2**2 + 36 * v2 + 125) % modulus
        assert gcd(selected, word) == root_support

        if m == 99:
            assert dropped == 164103042002881528216333
            assert pow(b, 9, dropped) == 1 and gcd(dropped, pow(b, 3, dropped) - 1) == 1
            for p, label, value, word in ((199, 127, 56, 0), (991, 694, 399, 282)):
                assert all(p % k for k in range(2, isqrt(p) + 1))
                assert selected % p == 0
                assert (s % p, z % p, polynomial(z, p)) == (label, value, word)
            assert pow(z, -1, 199) == 32 and polynomial(32, 199) == 0

        print(m, bits, N % m, N % h, root_support, literal_same)


if __name__ == "__main__":
    replay()
