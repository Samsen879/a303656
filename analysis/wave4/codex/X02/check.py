"""Independent dense BBMST replay and congruence-based cover checker."""
import argparse
import csv
from fractions import Fraction as Q
from itertools import product
import gzip
import json
import random
from math import gcd, isqrt, lcm, prod
from pathlib import Path

import numpy as np


def labelled_cells(n, m, p, c):
    x = np.array([pow(3, c[0] + 2*i, p) for i in range(n)], dtype=np.int64)
    y = np.array([pow(5, c[1] + 2*j, p) for j in range(m)], dtype=np.int64)
    return (x[:, None] + y) % p


def cover_count(periods, c, targets):
    n, m = (lcm(*(a[axis] for a in periods.values())) for axis in range(2))
    covered = np.zeros((n, m), dtype=bool)
    for p, z in targets.items():
        a, b = periods[p]
        for i, j in zip(*np.nonzero(labelled_cells(a, b, p, c) == z)):
            covered[i::a, j::b] = True
    return covered.size - np.count_nonzero(covered), covered.size


def dense(c, rows):
    # Store actual probability per cell and allocate a parent's probability
    # by first computing its total covered and uncovered allocations.
    state = {(0, 0): Q(1)}
    seen = set()
    u = v = 1
    rng = random.Random(int(rows[0]["instance"]))
    for row in rows:
        n, m = int(row["prefix_n"]), int(row["prefix_m"])
        delta = Q(row["delta"])
        points = list(product(range(n), range(m)))
        masks, covered = [], set()
        for p_str, z in json.loads(row["targets"]).items():
            p = int(p_str)
            labels = {(i, j): (pow(3, c[0]+2*i, p) + pow(5, c[1]+2*j, p)) % p
                      for i, j in points}
            strategy = row["strategy"]
            if strategy in ("max", "greedy"):
                scores = [Q(0)] * p
                for (i, j), label in labels.items():
                    if strategy == "max" or (i, j) not in covered:
                        scores[label] += state[i % u, j % v]
                assert z == scores.index(max(scores))
            if strategy == "rand":
                assert z == rng.randrange(p)
            hits = {cell for cell, label in labels.items() if label == z}
            masks.append(hits)
            covered |= hits
        new_state, new_seen = {}, set()
        first = second = diag = Q(0)
        width = (n//u)*(m//v)
        for (i, j), weight in state.items():
            block = set(product(range(i, n, u), range(j, m, v)))
            hits = block & covered
            misses = block - hits
            alpha = Q(len(hits), width)
            first += weight*alpha
            second += weight*alpha**2
            diag += weight*sum(Q(len(mask & block), width)**2 for mask in masks)
            clean_share = min(Q(1), (1-alpha)/(1-delta))
            if hits:
                new_state.update(dict.fromkeys(hits, weight*(1-clean_share)/len(hits)))
            if misses:
                new_state.update(dict.fromkeys(misses, weight*clean_share/len(misses)))
            new_seen.update(block if (i, j) in seen else hits)
        assert sum(new_state.values()) == 1
        left = sum(w for cell, w in new_state.items() if cell not in new_seen)
        actual = first, second, diag, Q(len(points)-len(new_seen), len(points)), left
        assert actual == tuple(Q(row[k]) for k in
                               ("E_alpha", "E_alpha2", "diag", "uniform_left", "distorted_left"))
        weights = " ".join(str(new_state[cell]) for cell in points)
        assert weights == row["state"]
        state, seen, u, v = new_state, new_seen, n, m
    return state


def read_csv(path):
    if path.exists():
        with path.open(newline="") as stream:
            return list(csv.DictReader(stream))
    with gzip.open(str(path) + ".gz", "rt", newline="") as stream:
        return list(csv.DictReader(stream))


def periods_and_margins(path):
    meta = json.loads((path / "pool.json").read_text())
    n, m, ceiling = (meta[key] for key in ("n", "m", "ceiling"))

    def prime(p):
        return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

    if ceiling:
        eligible = {p for p in range(7, ceiling+1, 4)
                    if pow(9, n, p) == pow(25, m, p) == 1 and prime(p)}
    else:
        factors = {int(p): e for p, e in meta["gcd_factors"].items()}
        assert all(prime(p) and e > 0 for p, e in factors.items())
        assert prod(p**e for p, e in factors.items()) == gcd(9**n-1, 25**m-1)
        eligible = {p for p in factors if p > 3 and p % 4 == 3}
    periods = {int(p): ab for p, ab in meta["periods"].items()}
    assert eligible == periods.keys()
    for p, (a, b) in periods.items():
        for g, h, side in ((9, a, n), (25, b, m)):
            assert side % h == 0 and pow(g, h, p) == 1
            assert all(pow(g, d, p) != 1 for d in range(1, h))
    margins = []
    for c in product(range(2), repeat=2):
        total = Q(0)
        for p, (a, b) in periods.items():
            counts = np.bincount(labelled_cells(a, b, p, c).ravel(), minlength=p)
            total += Q(int(counts.max()), a*b)
        margins.append(1-total)
    return periods, margins


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--controls", action="store_true")
    parser.add_argument("--require-full", action="store_true")
    args = parser.parse_args()
    if args.controls:
        control_rows = read_csv(args.paths[0])
        groups = {}
        for row in control_rows:
            groups.setdefault(row["instance"], []).append(row)
        for rows in groups.values():
            dense(tuple(map(int, rows[0]["c"])), rows)
        assert len(groups) == 10
        print("10 exact dense replays matched")
        return
    for path in args.paths:
        periods, margins = periods_and_margins(path)
        checked = {}
        rows = read_csv(path / "final.csv")
        classes = {row["c"] for row in rows}
        all_classes = {"00", "01", "10", "11"}
        assert classes and classes <= all_classes
        if args.require_full:
            assert classes == all_classes
        grid = {(c, order, delta, strategy, seed)
                for c, order, delta in product(classes, ("prime", "pp"),
                                               ("0.05", "0.1", "0.25", "0.5", "c1", "c2"))
                for strategy, seed in (("greedy", "0"), ("max", "0"),
                                       *(("rand", str(i)) for i in range(20)))}
        assert len(rows) == len(grid)
        assert grid == {tuple(row[key] for key in ("c", "order", "schedule", "strategy", "seed"))
                        for row in rows}
        for row in rows:
            key = row["c"], row["targets"]
            if key not in checked:
                targets = {int(p): z for p, z in json.loads(row["targets"]).items()}
                count, size = cover_count(periods, tuple(map(int, row["c"])), targets)
                checked[key] = Q(count, size)
            assert checked[key] == Q(row["uniform_left"])
            assert (checked[key] == 0) == bool(int(row["cover"]))
        assert min(margins) > 0
        print(f"{path.name}: {len(checked)} distinct target maps checked; "
              f"minimum all-target uniform margin {min(margins)}")


if __name__ == "__main__":
    main()
