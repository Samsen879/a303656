"""Translate the frozen Boolean CP-SAT constraints into DIMACS."""
import argparse
from itertools import accumulate, combinations
import json
from math import gcd, lcm
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("instance", type=Path)
parser.add_argument("cnf", type=Path)
parser.add_argument("--anchors", type=int, nargs="*", default=[])
args = parser.parse_args()

instance = json.loads(args.instance.read_text())
n = instance["N"]
rows = instance["moduli"]
orders = [m for _, m in rows]
starts = list(accumulate(orders, initial=1))
anchor_vars = [start for (p, _), start in zip(rows, starts) if p in args.anchors]

anchor_period = 1
for p in args.anchors:
    m = dict(rows)[p]
    if gcd(anchor_period, m) != 1:
        raise ValueError("anchor orders must be pairwise coprime")
    anchor_period = lcm(anchor_period, m)

count = n + sum(m * (m - 1) // 2 for m in orders) + len(anchor_vars)
with args.cnf.open("w") as output:
    print(f"p cnf {starts[-1] - 1} {count}", file=output)
    for start, end in zip(starts, starts[1:]):
        for first, second in combinations(range(start, end), 2):
            print(-first, -second, 0, file=output)
    for cell in range(n):
        print(*(start + cell % m for start, m in zip(starts, orders)), 0, file=output)
    for var in anchor_vars:
        print(var, 0, file=output)
