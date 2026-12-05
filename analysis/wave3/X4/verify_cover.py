#!/usr/bin/env python3
"""Verify self-contained X4 covering certificates with Python's standard library."""

import argparse
from itertools import product
import json
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def is_prime(p):
    if type(p) is not int or p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    return all(p % q for q in range(3, isqrt(p) + 1, 2))


def order(base, p, limit):
    residue = 1
    for exponent in range(1, limit + 1):
        residue = residue * base % p
        if residue == 1:
            return exponent
    raise ValueError(f"{base} lacks an order dividing the declared period modulo {p}")


def verify(certificate):
    model = certificate["instance"]
    bases, coefficients, vary = model["bases"], model["coefficients"], model["vary"]
    period, prime_filter = model["N"], model["filter"]
    if (not (len(bases) == len(coefficients) == len(vary)) or not any(vary)
            or type(period) is not int or period < 1
            or any(type(g) is not int or g < 2 for g in bases)
            or any(type(f) is not int or f == 0 for f in coefficients)
            or any(type(flag) is not bool for flag in vary)
            or prime_filter not in {"all", "inert"}):
        raise ValueError("invalid instance")
    used = set()
    quotient = [1] * len(bases)
    for p, target in certificate["chosen"]:
        if (not is_prime(p) or p in used or type(target) is not int or not 0 <= target < p
                or (prime_filter == "inert" and p % 4 != 3)
                or ("prime_pool" in model and p not in model["prime_pool"])
                or gcd(p, prod(bases) * prod(coefficients)) != 1):
            raise ValueError(f"invalid prime or target: {(p, target)}")
        used.add(p)
        for axis, (base, varies) in enumerate(zip(bases, vary, strict=True)):
            if varies:
                if pow(base, period, p) != 1:
                    raise ValueError(f"{p} is not allowed at period {period}")
                quotient[axis] = lcm(quotient[axis], order(base, p, period))

    for cell in product(*(range(length) for length in quotient)):
        if not any(
            sum(f * pow(g, i, p)
                for f, g, i in zip(coefficients, bases, cell, strict=True)) % p == target
            for p, target in certificate["chosen"]
        ):
            raise ValueError(f"uncovered cell: {cell}")
    return prod(quotient), period ** sum(vary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", nargs="+", type=Path)
    for path in parser.parse_args().certificates:
        try:
            representatives, cells = verify(json.loads(path.read_text(encoding="utf-8")))
        except (ValueError, KeyError, TypeError) as error:
            raise SystemExit(f"FAIL {path}: {error}") from error
        print(f"PASS {path}: {representatives} representative cells certify {cells}")


if __name__ == "__main__":
    main()
