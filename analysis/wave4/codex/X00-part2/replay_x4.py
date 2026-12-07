#!/usr/bin/env python3
"""Replay the 58 original X4 results using the Part 2 tools."""
import argparse
import csv
from fractions import Fraction
import json
from math import prod
from pathlib import Path
import sys

from pysat.solvers import Cadical195

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from x00p2_cnf import Formula, density_bound, tables
from x00p2_verify_cover import verify


def read_json(path):
    return json.loads(path.read_text())


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def replay(directory, output):
    records = {r["instance"]["id"]: r for r in read_json(directory / "instances.json")}
    bounds = read_json(directory / "bounds.json")
    sat_stats = read_json(directory / "sat_stats.json")
    with (directory / "results.csv").open(newline="") as source:
        expected = list(csv.DictReader(source))
    require(len(expected) == len(records) == 58, "historical fixture size")
    stat = {"COVER": 0, "UNSAT (exact fibre bound)": 0}
    verified = set()
    for row in expected:
        name = row["instance"]
        record = records.pop(name)
        model = record["instance"]
        labels = record["allowed_primes"]
        model = {**model, "prime_pool": [r["p"] for r in labels]}
        local = list(tables(model, max_local=100_000_000))
        require(len(local) == int(row["allowed_primes"]), f"{name}: prime count")
        require(prod(model["N"] if v else 1 for v in model["vary"]) == int(row["cells"]),
                f"{name}: ambient cells")
        for (p, axes), label in zip(local, labels, strict=True):
            require(p == label["p"] and all(len(axis) == (h if v else 1)
                    for axis, h, v in zip(axes, label["orders"], model["vary"], strict=True)),
                    f"{name}: allowed prime or order mismatch at {p}")

        stage = {}
        if sum(model["vary"]) == 1:
            formula = Formula(local)
            with Cadical195(bootstrap_with=formula.clauses()) as solver:
                solver.configure({"seed": 0})
                require(solver.solve(), f"{name}: expected SAT from CNF")
                chosen = formula.chosen(solver.get_model())
            stats = dict(cnf_variables=formula.nvars, cnf_clauses=formula.nclauses,
                         decision_variables=sum(map(len, formula.targets.values())))
            require(stats == sat_stats.pop(name), f"{name}: CNF dimensions mismatch")
            stage.update(**stats, solver="CaDiCaL 1.9.5")
            decision = "COVER"
        else:
            chosen = [[p, sum(axis[0] for axis in axes) % p]
                      for p, axes in local if all(len(axis) == 1 for axis in axes)][:1]
            if chosen:
                decision = "COVER"
                stage["presolve"] = "constant fibre"
            else:
                decision = "UNSAT (exact fibre bound)"
                total, maxima = density_bound(local)
                frozen = bounds.pop(name)
                claimed = [(r["p"], r["largest_fibre"], r["local_cells"])
                           for r in frozen["local_maxima"]]
                require(maxima == claimed and total == Fraction(*frozen["density"]) and total < 1,
                        f"{name}: exact density mismatch")
                stage["density"] = str(total)

        require(decision == row["decision"], f"{name}: verdict mismatch")
        if chosen:
            stage["chosen"] = chosen
            stage["checked_cells"] = prod(verify(model, chosen))
            for suffix in ("", "-pinned") if sum(model["vary"]) == 1 else ("",):
                witness = directory / "certificates" / f"{name}{suffix}.json"
                cert = read_json(witness)
                require(cert["instance"] == record["instance"], f"{witness}: model mismatch")
                verify(model, cert["chosen"])
                verified.add(witness.name)
        stat[decision] += 1
        print(json.dumps(dict(instance=name, decision=decision, **stage), sort_keys=True), file=output)
    require(not records and not bounds and not sat_stats, "unverified records")
    require(verified == {p.name for p in (directory / "certificates").glob("*.json")},
            "unverified historical witnesses")
    require(stat == {"COVER": 30, "UNSAT (exact fibre bound)": 28}, "unexpected verdict totals")
    print(f"PASS 58 X4 results, 32 historical witnesses, {stat}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    args = parser.parse_args()
    replay(args.fixture, sys.stdout)


if __name__ == "__main__":
    main()
