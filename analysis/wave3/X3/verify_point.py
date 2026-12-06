#!/usr/bin/env python3
"""Check X3 CSVs and certificates without importing the census or its helpers."""

import argparse
from array import array
from collections import Counter
import csv
from itertools import zip_longest
import json
from math import isqrt
from pathlib import Path
import random


SEED = 20261204
SAMPLE_SIZE = 50
CENSUS_COLUMNS = ("M", "p", "k", "Nmax", "argmax_z", "Ndiff")
INDEX2_COLUMNS = ("M", "p", "Nmax", "(M+1)/2", "match")


def require(condition, problem):
    if not condition:
        raise ValueError(problem)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def admissible(m, p):
    require(m % 2 == 1 and prime(m), f"M is not an odd prime: {m}")
    require(p % 4 == 3 and (p - 1) % m == 0 and prime(p),
            f"p is not admissible for M={m}: {p}")


def subgroup(m, p):
    if p == 2 * m + 1:
        return {x * x % p for x in range(1, m + 1)}
    # There is no primitive-root calculation here. Check successive bases
    # until an element generates exactly M distinct powers.
    for base in range(2, p):
        step = pow(base, (p - 1) // m, p)
        if step == 1:
            continue
        group = {pow(step, j, p) for j in range(m)}
        require(len(group) == m, f"incorrect subgroup order at {(m, p)}")
        return group
    raise ValueError("no subgroup generator")


def pairs_at(group, p, z, v):
    right = {v * h % p for h in group}
    return [[x, (z - x) % p] for x in sorted(group) if (z - x) % p in right]


def brute_quotient(group, p):
    """Enumerate all ordered sums at z=1 by labeling actual cosets."""
    labels = array("H", [0]) * p
    ordinal = 0
    for v in range(1, p):
        if not labels[v]:
            ordinal += 1
            for h in group:
                labels[v * h % p] = ordinal
    require(ordinal * len(group) == p - 1, f"incomplete coset partition at p={p}")
    inputs = labels[2:]
    frequencies = Counter(zip(inputs, reversed(inputs)))
    return (
        max(n for (left, right), n in frequencies.items() if left == right),
        max(n for (left, right), n in frequencies.items() if left != right),
    )


def sparse_different(group, m, p):
    """Use ordered collisions in normalized coset buckets, not point counts."""
    # For two distinct decompositions of 1 in the same bucket, take
    # u=x1/x2 and v=y1/y2. Then x2=(1-v)/(u-v) and y2=(u-1)/(u-v).
    # Each bucket of size n contributes n*(n-1) ordered collisions.
    u_minus_one = {u: pow(u - 1, m, p) for u in group if u != 1}
    buckets = Counter()
    for u, up in u_minus_one.items():
        for v, vp in u_minus_one.items():
            if u == v or (-vp) % p == up:
                continue
            factor = pow((u - v) % p, -m, p)
            buckets[-vp * factor % p, up * factor % p] += 1
    peak = max(buckets.values(), default=0)
    root = isqrt(4 * peak + 1)
    require(root * root == 4 * peak + 1, f"invalid collision count at {(m, p)}")
    return (1 + root) // 2


def independent_maxima(group, m, p):
    if p > 65_535 and m <= 211:
        sums = Counter((x + y) % p for x in group for y in group)
        sums.pop(0, None)
        return max(sums.values()), sparse_different(group, m, p)
    return brute_quotient(group, p)


def sieve(limit):
    table = bytearray(b"\1") * (limit + 1)
    table[:2] = b"\0\0"
    for q in range(2, isqrt(limit) + 1):
        if table[q]:
            table[q*q::q] = b"\0" * ((limit - q*q) // q + 1)
    return table


def expected_domain(kind, table):
    m_limit = {"small": 211, "wide": 2_000, "index2": 100_000}[kind]
    for m in range(3, m_limit + 1, 2):
        if not table[m]:
            continue
        if kind == "small":
            candidates = range(2 * m + 1, 10_000_001, 4 * m)
        elif kind == "wide":
            candidates = range(2 * m + 1, 400 * m + 2, 4 * m)
        else:
            candidates = (2 * m + 1,)
        for p in candidates:
            if table[p]:
                yield m, p


def read_rows(file, header):
    with file.open(newline="", encoding="utf-8") as stream:
        records = csv.reader(stream)
        require(tuple(next(records, ())) == header, f"invalid header in {file.name}")
        for row in records:
            require(len(row) == len(header), f"invalid field count in {file.name}: {row}")
            if header == INDEX2_COLUMNS:
                require(row[-1] in {"true", "false"}, f"invalid match flag: {row}")
                yield (*map(int, row[:-1]), row[-1] == "true")
            else:
                yield tuple(map(int, row))


def verify_sample(kind, row):
    m, p = row[:2]
    admissible(m, p)
    group = subgroup(m, p)
    if kind == "index2":
        nonsquare = next(z for z in range(2, p) if z not in group)
        observed = max(len(pairs_at(group, p, z, 1)) for z in (1, nonsquare))
        opposite = {nonsquare * h % p for h in group}
        mixed = [sum((z - x) % p in opposite for x in group) for z in (1, nonsquare)]
        require((observed, (m + 1) // 2, observed == (m + 1) // 2) == row[2:],
                f"index-2 maximum disagrees: {row}")
        require(mixed == [(m - 1) // 2] * 2, f"index-2 L4 control disagrees: {row}")
        return
    _, _, _, same, z, different = row
    require(len(pairs_at(group, p, z, 1)) == same, f"argmax point disagrees: {row}")
    require(independent_maxima(group, m, p) == (same, different),
            f"exact maxima disagree: {row}")


def verify_violations(path, expected):
    with path.open(encoding="utf-8") as stream:
        records = json.load(stream)
    require(isinstance(records, list), "violations.json must contain a list")
    observed = set()
    points = set()
    for entry in records:
        kind, m, p, z, v, count, bound, pairs = (
            entry[key] for key in ("kind", "M", "p", "z", "v", "count", "bound", "pairs")
        )
        admissible(m, p)
        require(kind in {"same", "different"}, f"unknown violation kind: {kind}")
        group = subgroup(m, p)
        require(0 < z < p and 0 < v < p and v == min(v * h % p for h in group),
                f"invalid violation representative: {entry}")
        require((v == 1) == (kind == "same"), f"violation kind disagrees: {entry}")
        require(bound == (m + (1 if kind == "same" else -1)) // 2,
                f"violation bound disagrees: {entry}")
        require(count > bound and count == len(pairs) and pairs == pairs_at(group, p, z, v),
                f"violation pairs disagree: {entry}")
        point = (kind, m, p, z, v)
        require(point not in points, f"duplicate violation: {point}")
        points.add(point)
        observed.add((kind, m, p))
    require(observed == expected, f"violation rows disagree: {observed ^ expected}")
    return len(points)


def verify_all(directory):
    table = sieve(10_000_000)
    expected_violations = set()
    rng = random.Random(SEED)
    wide_overlap = {}
    index2_maxima = {}
    inputs = (
        ("small", "census_small.csv", CENSUS_COLUMNS),
        ("wide", "census_wide.csv", CENSUS_COLUMNS),
        ("index2", "index2.csv", INDEX2_COLUMNS),
    )
    for kind, filename, header in inputs:
        path = directory / filename
        count = sum(1 for _ in expected_domain(kind, table))
        chosen = set(rng.sample(range(1, count + 1), SAMPLE_SIZE))
        seq = zip_longest(expected_domain(kind, table), read_rows(path, header))
        for i, (expected, row) in enumerate(seq, 1):
            require(row is not None and row[:2] == expected,
                    f"{filename} data row {i}: expected {expected}, got {row}")
            m, p = row[:2]
            if kind == "index2":
                _, _, same, bound, match = row
                require(bound == (m + 1) // 2 and same == (p + 1) // 4
                        and match == (same == bound), f"inconsistent index-2 row: {row}")
                require(index2_maxima.pop((m, p), same) == same,
                        f"index-2 overlap disagrees: {row}")
            else:
                _, _, k, same, z, different = row
                require(k * m + 1 == p and 0 < z < p and 2 <= same <= m
                        and 1 <= different <= m, f"inconsistent census row: {row}")
                if different > (m - 1) // 2:
                    expected_violations.add(("different", m, p))
                if kind == "small" and k <= 400:
                    wide_overlap[m, p] = row
                if kind == "wide" and m <= 211:
                    require(wide_overlap.pop((m, p), None) == row,
                            f"small/wide overlap disagrees: {row}")
                if k == 2:
                    previous = index2_maxima.setdefault((m, p), same)
                    require(previous == same, f"index-2 overlap disagrees: {row}")
            if same > (m + 1) // 2:
                expected_violations.add(("same", m, p))
            if i in chosen:
                verify_sample(kind, row)
        print(f"{filename}: eligibility/order verified for {count} rows, "
              f"exact counts verified on {len(chosen)} samples", flush=True)
        print(f"  sample data rows (seed {SEED}): {','.join(map(str, sorted(chosen)))}",
              flush=True)
    require(not wide_overlap and not index2_maxima, "expected CSV overlap is incomplete")
    violations = verify_violations(directory / "violations.json", expected_violations)
    print(f"violations.json: verified {violations} point certificates and row coverage")
    print("PASS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("point", nargs="*", type=int, metavar="M p z")
    parser.add_argument("--v", type=int, default=1, help="second coset representative")
    parser.add_argument("--directory", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    if not args.point:
        if args.v != 1:
            parser.error("--v requires M p z")
        verify_all(args.directory)
        return
    if len(args.point) != 3:
        parser.error("supply all three point arguments M p z")
    m, p, z = args.point
    admissible(m, p)
    require(0 < z < p and 0 < args.v < p, "z and v must lie in [1,p-1]")
    pairs = pairs_at(subgroup(m, p), p, z, args.v)
    print(json.dumps({"M": m, "p": p, "z": z, "v": args.v, "count": len(pairs), "pairs": pairs}))


if __name__ == "__main__":
    main()
