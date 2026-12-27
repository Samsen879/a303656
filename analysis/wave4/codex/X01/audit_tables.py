#!/usr/bin/env python3
"""Check coverage and exact invariants over the generated tables."""
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from independent import ell_power, exact, fk


def rows(path):
    with path.open() as stream:
        for row in csv.reader(stream):
            if row[0] != "p":
                yield tuple(map(int, row))


def scope(lo, hi):
    for p in fk.inert_primes(lo, hi):
        h3, h5 = fk.periods(p)
        for q in fk.support(p):
            A, B = ell_power(h3, q), ell_power(h5, q)
            for c in range(4):
                yield p, c, q, A, B, h3, h5


def main(path):
    exact((path / "violations.txt").read_text(), "NONE\n", "bound report")
    weights = defaultdict(Counter)
    for p, c, q, A, B, nz, same, n, count in rows(path / "census_full.csv"):
        if not (0 <= n <= min(A, B) and count > 0 and nz in (0, 1) and same in (0, 1)):
            raise ValueError(("invalid full row", p, c, q, n))
        if not nz and n:
            exact((same, n), (0, min(A, B)), ("zero-target intersection", p, c, q))
        bucket = weights[p, c, q, A, B]
        bucket[nz] += count
        bucket["incidences"] += n*count
    for p, c, q, A, B, h3, h5 in scope(7, 10000):
        count = h3*h5//(A*B)
        actual = weights.pop((p, c, q, A, B))
        exact(dict(actual), {0: count, 1: (p-1)*count, "incidences": h3*h5},
              ("full coverage", p, c, q))
    exact(dict(weights), {}, "extra full strata")

    samples = Counter()
    sample_rows = 0
    endpoint_rows = 0
    for p, c, q, A, B, zero, nz, count in rows(path / "census_sampled.csv"):
        if not (0 <= nz <= min(A, B) and zero in (0, min(A, B)) and count > 0):
            raise ValueError(("invalid sample row", p, c, q, nz, zero, count))
        if A == B == q and p == 2*q+1:
            # The only lower state in a class pair at index two. Equal
            # cosets reach (q+1)/2 at nonsquare z/u. Opposite cosets have a
            # full zero slice and exactly (q-1)/2 hits at any nonzero z.
            exact(nz, (q-1)//2 if zero else (q+1)//2, ("sample endpoint", p, c))
            endpoint_rows += 1
        samples[p, c, q, A, B] += count
        sample_rows += 1
    draws = sum(samples.values())
    strata = len(samples)
    for p, c, q, A, B, _, _ in scope(10001, 1000000):
        exact(samples.pop((p, c, q, A, B)), 2000, ("sample coverage", p, c, q))
    exact(dict(samples), {}, "extra sampled strata")

    seen = set()
    for p, c, q, r, numerator, denominator, z in rows(path / "equidist.csv"):
        h3, h5 = fk.periods(p)
        U, V = ell_power(h3, q), ell_power(h5, q)
        if r:
            U *= ell_power(h3, r)
            V *= ell_power(h5, r)
        key = p, c, q, r
        if not (denominator > 0 and denominator <= numerator <= U*V*denominator
                and 0 <= z < p and key not in seen):
            raise ValueError(("invalid equidistribution row", key))
        seen.add(key)
    for p, c, q, _, _, _, _ in scope(7, 20000):
        for r in [0, *(r for r in fk.support(p) if r > q)]:
            seen.remove((p, c, q, r))
    exact(seen, set(), "extra equidistribution strata")
    print(f"PASS full and equidistribution coverage; {draws:,} draws, "
          f"{strata:,} sampled strata, {sample_rows:,} sample rows, "
          f"{endpoint_rows:,} exact index-two sample profiles")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
