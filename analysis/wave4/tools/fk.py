#!/usr/bin/env python3
"""Command-line access to the frozen fibrekit definitions."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fibrekit as fk


def inert(value):
    p = int(value)
    if not fk.is_inert(p):
        raise ValueError(f"expected an inert prime, got {p}")
    return p


def pairs_without_duplicates(pairs):
    targets = {}
    for key, value in pairs:
        p = inert(key)
        if p in targets or type(value) is not int:
            raise ValueError("cover requires distinct inert primes and integer targets")
        targets[p] = value
    return targets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("periods", "weights", "fibre", "slice", "cover"):
        command = commands.add_parser(name)
        if name != "cover":
            command.add_argument("p", type=int)
        if name in ("fibre", "slice", "cover"):
            command.add_argument("c", choices=("00", "01", "10", "11"))
        if name in ("fibre", "slice"):
            command.add_argument("z", type=int)
        if name == "slice":
            command.add_argument("ell", type=int)
            command.add_argument("a0", type=int)
            command.add_argument("b0", type=int)
        if name == "cover":
            command.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if hasattr(args, "c"):
            c = tuple(map(int, args.c))
        if hasattr(args, "p"):
            p = inert(args.p)
        if args.command == "periods":
            h3, h5 = fk.periods(p)
            result = dict(h3=h3, h5=h5, supp=fk.support(p),
                          top_prime=fk.top_prime(p), top_prime_power=fk.top_prime_power(p))
        elif args.command == "weights":
            h3, h5 = fk.periods(p)
            # Select the reference implementation's exact direct-count path.
            fk._np = None
            result = {
                f"{i}{j}": str(Fraction(max(fk.fibre_counts(p, (i, j))), h3 * h5))
                for i, j in fk.CLASSES
            }
        elif args.command == "fibre":
            result = fk.fibre(p, c, args.z)
        elif args.command == "slice":
            if not fk.is_prime(args.ell):
                raise ValueError("ell must be prime")
            result = fk.slice_count(p, c, args.z, args.ell, args.a0, args.b0)
        else:
            targets = json.loads(args.file.read_text(encoding="utf-8"),
                                 object_pairs_hook=pairs_without_duplicates)
            if not isinstance(targets, dict):
                raise ValueError("cover requires a JSON object mapping primes to targets")
            result = fk.uncovered(c, targets)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
