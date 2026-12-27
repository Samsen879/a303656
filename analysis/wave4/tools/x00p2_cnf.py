#!/usr/bin/env python3
"""Encode periodic coverings with attainable targets and sequential AMO."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fibrekit


def native_model(c, primes):
    return dict(bases=[9, 25], coefficients=[3**int(c[0]), 5**int(c[1])],
                vary=[True, True], filter="acp", prime_pool=primes)


def tables(model, *, max_local=10_000_000):
    """Return (p, residue tables) ordered by prime."""
    bases, coefficients, vary = (model[k] for k in ("bases", "coefficients", "vary"))
    primes, kind, period = model["prime_pool"], model["filter"], model.get("N")
    if (not 1 <= len(bases) == len(coefficients) == len(vary) <= 2
            or not any(vary) or any(type(v) is not bool for v in vary)
            or any(type(g) is not int or g < 2 for g in bases)
            or any(type(f) is not int or f == 0 for f in coefficients)
            or kind not in ("acp", "inert", "all")
            or (period is not None and (type(period) is not int or period < 1))
            or not isinstance(primes, list)
            or any(type(p) is not int for p in primes) or len(set(primes)) != len(primes)):
        raise ValueError("invalid periodic model")
    remaining = max_local
    for p in sorted(primes):
        if (not 2 <= p <= 10**9 or not fibrekit.is_prime(p)
                or (kind != "all" and p % 4 != 3) or (kind == "acp" and p <= 3)
                or gcd(p, prod(bases) * prod(coefficients)) != 1):
            raise ValueError(f"invalid prime {p}")
        lengths = [fibrekit.order(g, p) if v else 1
                   for g, v in zip(bases, vary, strict=True)]
        if period is not None and any(period % h for h in lengths):
            raise ValueError(f"an order at {p} does not divide N")
        remaining -= prod(lengths)
        if remaining < 0:
            raise ValueError("local cell budget exceeded")
        axes = [tuple(f * pow(g, i, p) % p for i in range(h))
                for g, f, h in zip(bases, coefficients, lengths, strict=True)]
        yield p, axes


def maximum(p, axes):
    """Exact local fibre maximum. Large dense products use target orbits."""
    if len(axes) == 1:
        return 1
    a, b = sorted(axes, key=len)
    d = gcd(len(a), len(b))
    if len(a) * len(b) <= p + ((p - 1) // d + 1) * len(a):
        return max(Counter((x + y) % p for x in a for y in b).values())
    # Multiplication by the common subgroup preserves both cosets.
    step = a[len(a) // d] * pow(a[0], -1, p) % p
    seen = bytearray(p)
    right = set(b)
    best = 0
    for z in range(p):
        if seen[z]:
            continue
        best = max(best, sum((z - x) % p in right for x in a))
        w = z
        while not seen[w]:
            seen[w] = 1
            w = w * step % p
    return best


def density_bound(records):
    maxima = [(p, maximum(p, axes), prod(map(len, axes))) for p, axes in records]
    return sum((Fraction(n, cells) for _, n, cells in maxima), Fraction()), maxima


def sequential(variables, auxiliaries):
    if len(variables) == 2:
        # Eliminate the single prefix variable in this degenerate counter.
        yield -variables[0], -variables[1]
        return
    for i, aux in enumerate(auxiliaries):
        yield -variables[i], aux
        if i:
            yield -auxiliaries[i - 1], aux
            yield -variables[i], -auxiliaries[i - 1]
    if auxiliaries:
        yield -variables[-1], -auxiliaries[-1]


class Formula:
    def __init__(self, records, *, max_cells=1_000_000, max_literals=10_000_000):
        self.records = records
        self.shape = tuple(lcm(*(len(axes[i]) for _, axes in records))
                           for i in range(len(records[0][1]) if records else 0))
        self.cells = prod(self.shape)
        if (self.cells > max_cells
                or self.cells * len(records) > max_literals
                or sum(prod(map(len, axes)) for _, axes in records) > max_literals):
            raise ValueError("CNF exceeds cell or incidence budget")
        self.targets = {}
        self.auxiliaries = {}
        self.nvars = 0
        self.nclauses = self.cells
        for p, axes in records:
            values = sorted({sum(cell) % p for cell in product(*axes)})
            n = len(values)
            self.targets[p] = dict(zip(values, range(self.nvars + 1, self.nvars + n + 1)))
            self.nvars += n
            auxiliary_count = n - 1 if n > 2 else 0
            self.auxiliaries[p] = range(self.nvars + 1, self.nvars + 1 + auxiliary_count)
            self.nvars += auxiliary_count
            if n == 2:
                self.nclauses += 1
            elif n > 2:
                self.nclauses += 3 * n - 4

    def clauses(self):
        for p, choices in self.targets.items():
            yield from sequential(list(choices.values()), self.auxiliaries[p])
        for cell in product(*(range(n) for n in self.shape)):
            yield tuple(self.targets[p][sum(axis[i % len(axis)] for i, axis in zip(cell, axes)) % p]
                        for p, axes in self.records)

    def chosen(self, model):
        positive = {v for v in model if v > 0}
        return [[p, z] for p, choices in self.targets.items()
                for z, v in choices.items() if v in positive]

    def dimacs(self, output):
        print(f"p cnf {self.nvars} {self.nclauses}", file=output)
        for clause in self.clauses():
            print(*clause, 0, file=output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_bits", choices=("00", "01", "10", "11"))
    parser.add_argument("primes", nargs="*", type=int)
    parser.add_argument("--map", type=Path, help="write a JSON decision-variable map")
    parser.add_argument("--max-cells", type=int, default=1_000_000)
    parser.add_argument("--max-literals", type=int, default=10_000_000)
    args = parser.parse_args()
    try:
        model = native_model(args.class_bits, args.primes)
        formula = Formula(list(tables(model, max_local=args.max_literals)), max_cells=args.max_cells,
                          max_literals=args.max_literals)
        if args.map:
            args.map.write_text(json.dumps(formula.targets, indent=2) + "\n")
        formula.dimacs(sys.stdout)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
