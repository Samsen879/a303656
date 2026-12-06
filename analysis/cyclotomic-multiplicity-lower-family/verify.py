#!/usr/bin/env python3
"""Construct literal A303656 witnesses using two shifts equal to 28."""

import argparse
from itertools import combinations, product
from math import gcd, isqrt, prod


SHIFTS = ((3, 0), (1, 2))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def factors(n):
    result = []
    p = 2
    while p*p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            result.append((p, exponent))
        p = 3 if p == 2 else p+2
    if n > 1:
        result.append((n, 1))
    return result


def divisors(n):
    small, large = [], []
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            small.append(d)
            if d*d != n:
                large.append(n//d)
    return small+list(reversed(large))


def cyclotomic_values(k):
    """Evaluate the homogeneous factors Phi_(2d)(9,25), d dividing odd k."""
    require(k >= 1 and k % 2 == 1, "an odd positive exponent is required")
    parts = {}
    for d in divisors(k):
        divisor = prod(value for e, value in parts.items() if d % e == 0)
        quotient, remainder = divmod(9**d+25**d, divisor)
        require(remainder == 0 and quotient > 1, "cyclotomic integer factor")
        parts[d] = quotient
    return parts


def norm_blocks(k):
    require(k >= 1 and all(p % 4 == 3 for p, _ in factors(k)),
            "all exponent primes must be 3 modulo 4")
    parts = cyclotomic_values(k)
    require(parts[1] == 34, "anchor block")
    if 3 in parts:
        require(parts[3] == 13*37, "first split cyclotomic factor")
    blocks = tuple(b for d, value in parts.items()
                   for b in ((13, 37) if d == 3 else (value,)))
    require(all(gcd(a, b) == 1 for a, b in combinations(blocks, 2)), "coprime blocks")
    require(prod(blocks) == 9**k+25**k, "complete norm factor product")
    return blocks


def gaussian_product(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def conjugate(z):
    return z[0], -z[1]


def norm(z):
    a, b = z
    return a*a+b*b


def gaussian_gcd(z, w):
    """Euclidean gcd with exact integer rounding of both quotient coordinates."""
    while w != (0, 0):
        numerator = gaussian_product(z, conjugate(w))
        divisor = norm(w)
        quotient = tuple((2*x+divisor)//(2*divisor) for x in numerator)
        a, b = gaussian_product(w, quotient)
        remainder = z[0]-a, z[1]-b
        require(norm(remainder) < divisor, "Gaussian Euclidean step")
        z, w = w, remainder
    return z


def explicit_witnesses(k):
    """Yield the two original labels for each constructed canonical square pair."""
    z = 3**k, 5**k
    blocks = norm_blocks(k)
    pieces = tuple(gaussian_gcd(z, (block, 0)) for block in blocks)
    require(tuple(map(norm, pieces)) == blocks, "Gaussian block norms")
    for signs in product((False, True), repeat=len(pieces)-1):
        value = pieces[0]
        for part, use_conjugate in zip(pieces[1:], signs):
            value = gaussian_product(value, conjugate(part) if use_conjugate else part)
        a, b = sorted(map(abs, value))
        for c, d in SHIFTS:
            yield a, b, c, d


def original_witnesses(value):
    """Independent direct enumeration for small positive values."""
    d, p5 = 0, 1
    while p5+1 <= value:
        c, p3 = 0, 1
        while p3+p5 <= value:
            residual = value-p3-p5
            for a in range(isqrt(residual//2)+1):
                b = isqrt(residual-a*a)
                if a*a+b*b == residual:
                    yield a, b, c, d
            c, p3 = c+1, 3*p3
        d, p5 = d+1, 5*p5


def two_shift_count_by_factoring(k):
    """Exact reference count for small k, including any reps beyond the construction."""
    residual = 9**k+25**k
    require(residual % 8 == 2 and (residual//2) % 3 == 2,
            "one ramified factor and no diagonal pair")
    factorization = factors(residual)
    require(all(p == 2 or p % 4 == 1 for p, _ in factorization), "only split odd primes")
    return prod(e+1 for p, e in factorization if p != 2)


def check_construction(k, expected):
    value = 9**k+25**k+28
    require(value % 8 == 6, "ordinary value residue")
    constructed = list(explicit_witnesses(k))
    require(len(constructed) == len(set(constructed)) == expected, "no label collisions")
    require(all(0 <= a <= b and a*a+b*b+3**c+5**d == value
                for a, b, c, d in constructed), "literal witness verification")
    require({(c, d) for _, _, c, d in constructed} == set(SHIFTS), "shift labels")
    return set(constructed)


def controls():
    require({3**c+5**d for c, d in SHIFTS} == {28}, "exact shift collision")
    for k, expected, total in ((1, 2, 6), (3, 8, 31)):
        value = 9**k+25**k+28
        actual = check_construction(k, expected)
        direct = set(original_witnesses(value))
        chosen = {witness for witness in direct if witness[2:] in SHIFTS}
        require(actual == chosen and len(direct) == total
                and two_shift_count_by_factoring(k) == len(chosen), "complete toy controls")
        print(f"PASS k={k}, N={value}: {len(chosen)} selected-shift witnesses, {total} total")

    for s in (1, 2):
        k = 21**s
        blocks = (s+1)**2+1
        require(len(norm_blocks(k)) == blocks, "divisor-block count for 21**s")
        count = len(check_construction(k, 2**blocks))
        print(f"PASS s={s}, k={k}: {blocks} coprime blocks, {count} explicit witnesses")

    invalid_blocks = cyclotomic_values(17)
    require(gcd(invalid_blocks[1], invalid_blocks[17]) == 17,
            "split exponent prime can violate coprimality")
    require((0, 6, 0, 2) in set(original_witnesses(62)), "another shift may contribute")
    print("PASS the k=17 coprimality countercontrol and an additional shift at N=62")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--s", type=int, help="compute the certified construction size at k=21**s")
    args = parser.parse_args()
    if args.s is None:
        controls()
    else:
        require(args.s >= 0, "s must be nonnegative")
        k = 21**args.s
        blocks = len(norm_blocks(k))
        print(f"s={args.s}, k={k}: {blocks} coprime blocks, at least {2**blocks} witnesses")


if __name__ == "__main__":
    main()
