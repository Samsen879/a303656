#!/usr/bin/env python3
"""Independent verifier for native ACP_C(T,z) and frozen X4 witnesses."""
import argparse
from itertools import product
import json
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def prime(p):
    return (type(p) is int and 2 <= p <= 10**9
            and (p == 2 or (p % 2 and all(p % d for d in range(3, isqrt(p) + 1, 2)))))


def cycle_length(g, p, limit):
    value, length = g % p, 1
    while value != 1:
        if length >= limit:
            raise ValueError("order exceeds verification cell budget")
        value = value * g % p
        length += 1
    return length


def verify(model, chosen, *, max_cells=5_000_000):
    bases, coefficients, vary = (model[k] for k in ("bases", "coefficients", "vary"))
    pool, kind, period = model["prime_pool"], model["filter"], model.get("N")
    if (not 1 <= len(bases) == len(coefficients) == len(vary) <= 2
            or not any(vary) or any(type(v) is not bool for v in vary)
            or any(type(g) is not int or g < 2 for g in bases)
            or any(type(f) is not int or f == 0 for f in coefficients)
            or kind not in ("acp", "inert", "all")
            or (period is not None and (type(period) is not int or period < 1))
            or not isinstance(pool, list) or not isinstance(chosen, list)
            or any(type(p) is not int for p in pool) or len(set(pool)) != len(pool)):
        raise ValueError("invalid periodic model")
    if max_cells < 1:
        raise ValueError("verification cell budget must be positive")
    targets = {}
    for p, z in chosen:
        if type(p) is not int or p not in pool or p in targets or type(z) is not int or not 0 <= z < p:
            raise ValueError(f"invalid or repeated choice {(p, z)}")
        targets[p] = z

    for p in pool:
        if (not prime(p) or (kind != "all" and p % 4 != 3)
                or (kind == "acp" and p <= 3)
                or gcd(p, prod(bases) * prod(coefficients)) != 1):
            raise ValueError(f"invalid prime {p}")
        if period is not None and any(v and pow(g, period, p) != 1
                                      for g, v in zip(bases, vary, strict=True)):
            raise ValueError(f"prime {p} is not admitted by N")

    # For X4, coverage of this exact quotient for selected primes lifts to
    # the declared period. For ACP, include all T in the native torus.
    active = pool if kind == "acp" else list(targets)
    shape = [1] * len(bases)
    for p in active:
        for i, (g, v) in enumerate(zip(bases, vary, strict=True)):
            if v:
                # Derive orders via repeated multiplication, independently of
                # the encoder's factor-based order routine.
                shape[i] = lcm(shape[i], cycle_length(g, p, max_cells))
                if prod(shape) > max_cells:
                    raise ValueError(f"torus exceeds verification budget of {max_cells} cells")
    for cell in product(*(range(n) for n in shape)):
        for p, z in targets.items():
            total = sum(f * pow(g, i, p) for g, f, i in zip(bases, coefficients, cell, strict=True))
            if total % p == z:
                break
        else:
            raise ValueError(f"uncovered cell {cell}")
    return tuple(shape)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_bits", choices=("00", "01", "10", "11"))
    parser.add_argument("file", type=Path, help='JSON object {"T":[...],"chosen":[[p,z],...]}')
    parser.add_argument("--max-cells", type=int, default=5_000_000)
    args = parser.parse_args()
    try:
        cert = json.loads(args.file.read_text())
        c1, c2 = map(int, args.class_bits)
        model = dict(bases=[9, 25], coefficients=[3**c1, 5**c2],
                     vary=[True, True], filter="acp", prime_pool=cert["T"])
        print(json.dumps({"covered": True, "shape": verify(model, cert["chosen"],
                                                           max_cells=args.max_cells)}))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"FAIL {error}\n")


if __name__ == "__main__":
    main()
