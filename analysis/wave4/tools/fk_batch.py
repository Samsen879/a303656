#!/usr/bin/env python3
"""Write the inert-prime period table and exact round masses."""
import argparse
from array import array
from collections import defaultdict
import csv
from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys


def smallest_factors(n):
    """A zero entry at an index >= 2 indicates a prime."""
    spf = array("I", [0]) * (n + 1)
    for q in range(2, isqrt(n) + 1):
        if spf[q] == 0:
            for multiple in range(q * q, n + 1, q):
                if spf[multiple] == 0:
                    spf[multiple] = q
    return spf


def factors(n, spf):
    while n > 1:
        q = spf[n] or n
        power = 1
        while n % q == 0:
            n //= q
            power *= q
        yield q, power


def order(base, p, bound, primes):
    for q in primes:
        while bound % q == 0 and pow(base, bound // q, p) == 1:
            bound //= q
    return bound


def period_rows(x):
    spf = smallest_factors(x)
    for p in range(7, x + 1, 4):
        if spf[p]:
            continue
        m = (p - 1) // 2
        primes = [q for q, _ in factors(m, spf)]
        h3 = order(9, p, m, primes)
        h5 = order(25, p, m, primes)
        powers = [*factors(h3, spf), *factors(h5, spf)]
        yield p, h3, h5, max(q for q, _ in powers), max(v for _, v in powers), max(h3, h5)


def write_tables(x, output_dir):
    masses = defaultdict(lambda: (0, Fraction(), Fraction()))
    with (output_dir / f"periods_{x}.tsv").open("w", encoding="ascii", newline="") as out:
        table = csv.writer(out, delimiter="\t", lineterminator="\n")
        table.writerow(("p", "h3", "h5", "top", "top_pp", "H"))
        for p, h3, h5, top, top_pp, h in period_rows(x):
            table.writerow((p, h3, h5, top, top_pp, h))
            count, w, m = masses[top]
            masses[top] = count + 1, w + Fraction(1, h), m + Fraction(1, p)
    with (output_dir / f"round_masses_{x}.tsv").open("w", encoding="ascii", newline="") as out:
        table = csv.writer(out, delimiter="\t", lineterminator="\n")
        table.writerow(("top", "n", "M_w", "M_m"))
        for top, (count, w, m) in sorted(masses.items()):
            table.writerow((top, count, w, m))


def main():
    # Exact fractions for the bounded census can exceed Python's default digit cap.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(100_000)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("x", type=int)
    parser.add_argument("--output-dir", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if not 0 <= args.x <= 10_000_000:
        parser.error("X must be between 0 and 10^7")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_tables(args.x, args.output_dir)


if __name__ == "__main__":
    main()
