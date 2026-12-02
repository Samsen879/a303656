#!/usr/bin/env python3
"""Exact controls for the split-prime witness family and its norm identities."""

import argparse
from collections import Counter
from itertools import product
from math import comb, isqrt, prod


SHIFTS = ((3, 0), (1, 2))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))


def first_split_primes(count):
    require(count >= 1, "the number of primes must be positive")
    primes = []
    p = 5
    while len(primes) < count:
        if is_prime(p):
            primes.append(p)
        p += 4
    return tuple(primes)


def square_pairs(n):
    """Canonical square pairs 0 <= a <= b for a fixed residual."""
    for a in range(isqrt(n//2)+1):
        b = isqrt(n-a*a)
        if a*a+b*b == n:
            yield a, b


def multiply_gaussian(z, w):
    x, y = z
    u, v = w
    return x*u-y*v, x*v+y*u


def selected_witnesses(primes):
    """Generate the full contribution of the two specified exponent labels."""
    pairs = [tuple(square_pairs(p)) for p in primes]
    require(all(len(options) == 1 for options in pairs), "split prime square pairs")
    pieces = [options[0] for options in pairs]
    for signs in product((-1, 1), repeat=len(pieces)-1):
        value = pieces[0]
        for (u, v), sign in zip(pieces[1:], signs):
            value = multiply_gaussian(value, (u, sign*v))
        a, b = sorted(map(abs, value))
        for c, d in SHIFTS:
            yield a, b, c, d


def literal_witnesses(value):
    """Enumerate every witness directly from the original definition."""
    power5, d = 1, 0
    while power5+1 <= value:
        power3, c = 1, 0
        while power3+power5 <= value:
            residual = value-power3-power5
            for a in range(isqrt(residual)+1):
                square = residual-a*a
                b = isqrt(square)
                if a <= b and b*b == square:
                    yield a, b, c, d
            power3, c = 3*power3, c+1
        power5, d = 5*power5, d+1


def check_family():
    require({3**c+5**d for c, d in SHIFTS} == {28}, "equal shifts")
    fixture = {1: (33, 6), 2: (93, 9), 3: (1133, 22), 4: (32073, 59)}
    for count in (*fixture, 12):
        primes = first_split_primes(count)
        value = 28+prod(primes)
        constructed = list(selected_witnesses(primes))
        selected = set(constructed)
        require(value % 4 == 1 and len(constructed) == len(selected) == 2**count,
                "family residue and distinct witnesses")
        require(all(0 <= a <= b and a*a+b*b+3**c+5**d == value
                    for a, b, c, d in constructed), "literal label arithmetic")
        require({(c, d) for _, _, c, d in selected} == set(SHIFTS), "exact shift labels")
        if count in fixture:
            all_witnesses = set(literal_witnesses(value))
            require((value, len(all_witnesses)) == fixture[count], "toy total")
            require(selected == {w for w in all_witnesses if w[2:] in SHIFTS},
                    "complete selected-shift contribution")
            print(f"PASS r={count}, N={value}: {len(selected)} selected witnesses, "
                  f"{len(all_witnesses)} total")
        else:
            print(f"PASS r={count}, N={value}: all {len(selected)} explicit witnesses")
    require((0, 5, 1, 1) in set(literal_witnesses(33)), "witness at a different shift")


def gaussian_prime_norms(limit):
    """Gaussian prime norms, with multiplicity of associate classes."""
    for p in range(2, limit+1):
        if is_prime(p):
            if p == 2:
                yield p, 1
            elif p % 4 == 1:
                yield p, 2
            elif p*p <= limit:
                yield p*p, 1


def check_norm_identity():
    for limit in (1, 2, 5, 13, 37, 121, 257, 611):
        # a>0, b>=0 is one representative per nonzero unit orbit.
        norm_counts = Counter(a*a+b*b
                              for a in range(1, isqrt(limit)+1)
                              for b in range(isqrt(limit-a*a)+1))
        cumulative = [0]
        for n in range(1, limit+1):
            cumulative.append(cumulative[-1]+norm_counts[n])
        left = prod(n**count for n, count in norm_counts.items())
        right = 1
        for norm, multiplicity in gaussian_prime_norms(limit):
            power = norm
            while power <= limit:
                right *= norm**(multiplicity*cumulative[limit//power])
                power *= norm
        require(left == right, "exact Gaussian norm convolution")
    print("PASS Gaussian norm convolution by integer products at eight cutoffs")


def check_binomial_step():
    for n in (1, 2, 4, 8, 16, 32, 64):
        divisor = 1
        for p in range(2, 2*n+1):
            if is_prime(p):
                power = p
                while power <= 2*n:
                    if power > n:
                        divisor *= p
                    power *= p
        require(comb(2*n, n) % divisor == 0, "prime-power divisor of the central binomial")
    print("PASS exact prime-power divisibility in seven central binomial coefficients")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--r", type=int, help="construct the input with r split primes")
    args = parser.parse_args()
    if args.r is None:
        check_family()
        check_norm_identity()
        check_binomial_step()
    else:
        primes = first_split_primes(args.r)
        print(f"r={args.r}, N={28+prod(primes)}, selected-shift witnesses={2**args.r}")


if __name__ == "__main__":
    main()
