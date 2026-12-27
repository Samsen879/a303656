"""Generate small exact replay fixtures and compare against the X00 checker."""
import argparse
import csv
import json
from fractions import Fraction as Q
from itertools import product
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from simulate import fk, simulate
from check import read_csv


def main():
    rows = []
    for i, (primes, order) in enumerate(product(
            ((23, 67), (7, 11), (7, 19), (7, 11, 31), (11, 31, 71)), ("prime", "pp"))):
        c = fk.CLASSES[i % 4]
        states = []

        def observe(n, m, density, scale):
            weights = (str(Q(density(i, j), n*m*scale))
                       for i, j in product(range(n), range(m)))
            states.append(" ".join(weights))

        fixed = {23: 1, 67: 57} if i == 0 else None
        strategy = ("greedy", "max", "rand")[i % 3]
        schedule = ("0.05", "0.25", "c1")[i % 3]
        if primes == (7, 11, 31):
            strategy, schedule = "greedy", "0.25"
        if fixed is not None:
            strategy = "fixed"
        rounds, final = simulate(primes, c, order, schedule, strategy, i, fixed, observe)
        targets = {int(p): z for p, z in json.loads(final["targets"]).items()}
        if primes == (7, 11, 31) and order == "prime":
            assert targets[31] == 4
        size = lcm(*(fk.periods(p)[0] for p in primes)) * lcm(*(fk.periods(p)[1] for p in primes))
        assert final["uniform_left"] == Q(fk.uncovered(c, targets), size)
        rows.extend(dict(instance=i, c="".join(map(str, c)), order=order,
                         strategy=strategy, state=state) | row
                    for row, state in zip(rounds, states, strict=True))
    assert any(row["inflation"] != "" and row["inflation"] < 0 for row in rows)
    assert any(row["inflation"] != "" and row["inflation"] > 0 for row in rows)
    writer = csv.DictWriter(sys.stdout, rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


def panel_samples(paths):
    for path in paths:
        row = next(r for r in read_csv(path / "final.csv") if
                   (r["c"], r["order"], r["strategy"], r["schedule"]) ==
                   ("00", "prime", "greedy", "0.25"))
        targets = {int(p): z for p, z in json.loads(row["targets"]).items()}
        n, m = (lcm(*(fk.periods(p)[axis] for p in targets)) for axis in range(2))
        count = fk.uncovered((0, 0), targets, limit=n*m)
        assert Q(count, n*m) == Q(row["uniform_left"])
        print(f"{path.name}: X00 matched {count}/{n*m} uncovered")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel-samples", nargs="+", type=Path)
    args = parser.parse_args()
    if args.panel_samples:
        panel_samples(args.panel_samples)
    else:
        main()
