#!/usr/bin/env python3
"""Recompute X4 instances, solve the controls, and write exact certificates."""

import argparse
from collections import Counter
import csv
from fractions import Fraction
from importlib.metadata import version
from itertools import product
import json
from math import gcd, prod
from pathlib import Path
import platform
import subprocess
import sys
from time import monotonic


ROOT = Path(__file__).resolve().parent
PERIODS = (315, 945, 3465, 15015)
PAIRS = ((2, 3), (2, 5), (3, 7), (5, 7), (7, 13))
FIELDS = ("instance", "allowed_primes", "cells", "decision", "certificate", "solver", "seconds")
SAT = "PySAT CaDiCaL 1.9.5"
TIME_LIMIT = 1200


def dump(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def factor(n):
    """Exact trial division, with no primality assumptions or factor database."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            exponent = 0
            while n % divisor == 0:
                n //= divisor
                exponent += 1
            factors.append([divisor, exponent])
        divisor = 3 if divisor == 2 else divisor + 2
    if n != 1:
        factors.append([n, 1])
    return factors


def reduced_order(g, p, multiple):
    order = multiple
    for q, _ in factor(multiple):
        while order % q == 0 and pow(g, order // q, p) == 1:
            order //= q
    return order


def model(instance, bases, coefficients, vary, n, prime_filter, prime_pool=None):
    data = {
        "id": instance, "bases": list(bases), "coefficients": list(coefficients),
        "vary": list(vary), "N": n, "filter": prime_filter,
    }
    if prime_pool is not None:
        data["prime_pool"] = prime_pool
    return data


def census(entry):
    n, bases, vary = entry["N"], entry["bases"], entry["vary"]
    excluded = prod(bases) * prod(entry["coefficients"])
    factors, common = None, None
    if "prime_pool" in entry:
        primes = entry["prime_pool"]
    else:
        common = gcd(*(g ** n - 1 for g, varies in zip(bases, vary, strict=True) if varies))
        factors = factor(common)
        primes = [p for p, _ in factors]
    allowed = []
    for p in primes:
        if excluded % p == 0 or (entry["filter"] == "inert" and p % 4 != 3):
            continue
        if any(pow(g, n, p) != 1 for g, varies in zip(bases, vary, strict=True) if varies):
            continue
        orders = [
            reduced_order(g, p, n if varies else p - 1)
            for g, varies in zip(bases, vary, strict=True)
        ]
        allowed.append({"p": p, "orders": orders})
    return {
        "instance": entry,
        "gcd": None if common is None else str(common),
        "factorization": factors,
        "allowed_primes": allowed,
    }


def specifications(controls):
    beta = controls["control-beta-315"]
    yield model("control-beta-315", (9, 25), (1, 1), (False, True), beta["N"],
                "inert", [row[0] for row in beta["prime_order_residue"]])
    yield model("control-erdos-24", (2,), (1,), (True,), controls["control-erdos-24"]["N"], "all")
    for n in PERIODS:
        for c1, c2 in product(range(2), repeat=2):
            yield model(f"negative-3-5-c{c1}{c2}-n{n}", (9, 25), (3 ** c1, 5 ** c2),
                        (True, True), n, "inert")
    for (a, b), n, prime_filter in product(PAIRS, PERIODS, ("inert", "all")):
        yield model(f"cal-{a}-{b}-{prime_filter}-n{n}", (a * a, b * b), (1, 1),
                    (True, True), n, prime_filter)


def source_witness(entry, control):
    varying_axis = entry["vary"].index(True)
    orders = {item["p"]: item["orders"][varying_axis] for item in census(entry)["allowed_primes"]}
    chosen = []
    for p, h, residue in control["prime_order_residue"]:
        if orders.get(p) != h or not 0 <= residue < h:
            raise ValueError(f"invalid pinned order or residue: {(p, h, residue)}")
        target = sum(
            f * pow(g, residue if varies else 0, p)
            for f, g, varies in zip(entry["coefficients"], entry["bases"], entry["vary"], strict=True)
        ) % p
        chosen.append([p, target])
    return {"instance": entry, "chosen": chosen}


def presolve(model_data, allowed):
    for item in allowed:
        if all(h == 1 for h in item["orders"]):
            p = item["p"]
            return {"decision": "COVER", "chosen": [[p, sum(model_data["coefficients"]) % p]],
                    "solver": "exact constant fibre"}

    densities = []
    for item in allowed:
        p = item["p"]
        terms = [
            [f * pow(g, i, p) % p for i in range(h)]
            for f, g, h in zip(model_data["coefficients"], model_data["bases"],
                               item["orders"], strict=True)
        ]
        largest = max(Counter((u + v) % p for u, v in product(*terms)).values())
        densities.append({"p": p, "largest_fibre": largest, "local_cells": prod(item["orders"])})
    bound = sum((Fraction(item["largest_fibre"], item["local_cells"]) for item in densities),
                start=Fraction(0))
    if bound < 1:
        return {
            "decision": "UNSAT (exact fibre bound)",
            "bound": {"density": [bound.numerator, bound.denominator], "local_maxima": densities},
            "solver": "exact fibre count",
        }
    return {}


def solve(instance, deadline):
    model_data, allowed = instance["instance"], instance["allowed_primes"]
    if sum(model_data["vary"]) == 2:
        result = presolve(model_data, allowed)
        if result:
            return result
    try:
        reply = subprocess.run(
            [sys.executable, str(ROOT / "solve_sat.py")],
            input=json.dumps([model_data, allowed]), text=True, capture_output=True, check=True,
            timeout=max(0, deadline - monotonic()),
        )
    except subprocess.TimeoutExpired:
        return {"decision": "UNKNOWN (time limit)", "solver": SAT}
    return {**json.loads(reply.stdout), "solver": SAT}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    destination = args.output
    destination.mkdir(parents=True, exist_ok=True)
    certificate_dir = destination / "certificates"
    certificate_dir.mkdir(exist_ok=True)
    controls = json.loads((ROOT / "source_controls.json").read_text(encoding="utf-8"))

    rows, instances, bounds, sat_stats = [], [], {}, {}
    for entry in specifications(controls):
        name = entry["id"]
        began = monotonic()
        record = census(entry)
        instances.append(record)
        decision = solve(record, began + TIME_LIMIT)
        elapsed = monotonic() - began
        if elapsed > TIME_LIMIT:
            decision = {"decision": "UNKNOWN (time limit)", "solver": decision["solver"]}
        if name in controls:
            dump(certificate_dir / f"{name}-pinned.json", source_witness(entry, controls[name]))

        certificate = ""
        if "chosen" in decision:
            certificate = f"certificates/{name}.json"
            dump(destination / certificate, {"instance": entry, "chosen": decision["chosen"]})
        if "bound" in decision:
            certificate = "bounds.json"
            bounds[name] = decision["bound"]
        if "cnf_variables" in decision:
            sat_stats[name] = {key: decision[key]
                               for key in ("decision_variables", "cnf_variables", "cnf_clauses")}

        rows.append({
            "instance": name, "allowed_primes": len(record["allowed_primes"]),
            "cells": entry["N"] ** sum(entry["vary"]), "decision": decision["decision"],
            "certificate": certificate, "solver": decision["solver"], "seconds": f"{elapsed:.6f}",
        })
        print(name, decision["decision"], rows[-1]["seconds"], flush=True)

    dump(destination / "instances.json", instances)
    dump(destination / "bounds.json", bounds)
    dump(destination / "sat_stats.json", sat_stats)
    dump(destination / "tool_versions.json", {
        "python": platform.python_version(),
        "python-sat": version("python-sat"),
        "six": version("six"),
        "sat_backend": SAT,
        "sat_seed": 0,
        "per_instance_limit_seconds": TIME_LIMIT,
    })
    with (destination / "results.csv").open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
