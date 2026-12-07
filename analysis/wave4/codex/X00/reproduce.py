#!/usr/bin/env python3
"""Check all frozen crude-census fields using exact round masses."""
import argparse
import csv
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path
import sys


THRESHOLDS = (3, 5, 7, 13, 31, 50, 100, 200, 500, 1000)
RANGES = ((3, 10), (10, 100), (100, 1000), (1000, 10000), (10000, 100000))
SCALE = 10**24


def rounded_bounds(terms, digits, divisor=1):
    """Bound the sum by integer endpoints in units of 1/SCALE."""
    lower = upper = 0
    for term in terms:
        floor, remainder = divmod(term.numerator * SCALE, term.denominator)
        lower += floor
        upper += floor + bool(remainder)
    unit = (SCALE // 10**digits) * divisor
    lo, hi = (round(Fraction(endpoint, unit)) for endpoint in (lower, upper))
    if lo != hi:
        raise ValueError("directed bounds do not establish a unique rounded value")
    return Decimal(lo).scaleb(-digits)


def rows(path):
    with path.open(encoding="ascii", newline="") as source:
        yield from csv.DictReader(source, delimiter="\t")


def summary(directory, x):
    rounds = {
        int(row["top"]): (int(row["n"]), Fraction(row["M_w"]), Fraction(row["M_m"]))
        for row in rows(directory / f"round_masses_{x}.tsv")
    }
    small = []
    for i, row in enumerate(rows(directory / f"periods_{x}.tsv")):
        if i == 25:
            break
        small.append([int(row[k]) for k in ("p", "h3", "h5", "top")])

    result = dict(X=x, n_inert=sum(r[0] for r in rounds.values()), small_primes=small)
    for limit in THRESHOLDS:
        stats = {}
        for index, suffix in ((1, "w"), (2, "m")):
            stats[f"head_{suffix}"] = rounded_bounds(
                (r[index] for q, r in rounds.items() if q <= limit), 4)
            stats[f"tail2_{suffix}"] = rounded_bounds(
                (r[index]**2 for q, r in rounds.items() if q > limit), 6)
        result[f"L={limit}"] = stats

    profile = []
    for lo, hi in RANGES:
        selected = [(q * w, q * m) for q, (_, w, m) in rounds.items() if lo <= q < hi]
        if selected:
            profile.append(dict(
                range=[lo, hi], n_rounds=len(selected),
                max_lM_w=rounded_bounds([max(w for w, _ in selected)], 3),
                mean_lM_w=rounded_bounds((w for w, _ in selected), 3, len(selected)),
                max_lM_m=rounded_bounds([max(m for _, m in selected)], 3),
            ))
    result["l_times_mass"] = profile
    result["largest_rounds_w"] = sorted(
        ([rounded_bounds([w], 4), q, count] for q, (count, w, _) in rounds.items()),
        reverse=True,
    )[:12]
    result["total_w"] = rounded_bounds((r[1] for r in rounds.values()), 4)
    result["total_m"] = rounded_bounds((r[2] for r in rounds.values()), 4)
    return result


def main():
    # Exact fractions for the bounded census can exceed Python's default digit cap.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(100_000)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    seed = Path(__file__).resolve().parents[2] / "_seed/data/round_mass/round_mass_crude_1e7.json"
    expected = json.loads(seed.read_text(), parse_float=Decimal)
    actual = summary(args.directory, expected["X"])
    if expected != actual:
        for field in sorted(expected.keys() | actual.keys()):
            if expected.get(field) != actual.get(field):
                print(f"{field}: expected {expected.get(field)!r}, got {actual.get(field)!r}")
        raise SystemExit("Frozen census mismatch")
    print(f"PASS all frozen census fields: {actual['n_inert']} inert primes, "
          f"total_w={actual['total_w']}, total_m={actual['total_m']} at seed precision")


if __name__ == "__main__":
    main()
