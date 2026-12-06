#!/usr/bin/env python3
"""Independently check X4's scope, allowed sets, census, and both kinds of proofs."""

import argparse
from collections import Counter
import csv
from decimal import Decimal
from fractions import Fraction
from itertools import product
import json
from math import gcd, prod
from pathlib import Path

from verify_cover import is_prime, order, verify


ROOT = Path(__file__).resolve().parent


def require(condition, error):
    if not condition:
        raise ValueError(error)


def json_file(path):
    return json.loads(path.read_text(encoding="utf-8"))


def expected_models(controls):
    yield ("control-beta-315", [9, 25], [1, 1], [False, True], 315, "inert",
           [p for p, _, _ in controls["control-beta-315"]["prime_order_residue"]])
    yield "control-erdos-24", [2], [1], [True], 24, "all", None
    for n in (315, 945, 3465, 15015):
        for c1 in (0, 1):
            for c2 in (0, 1):
                yield f"negative-3-5-c{c1}{c2}-n{n}", [9, 25], [3 ** c1, 5 ** c2], \
                    [True, True], n, "inert", None
    for a, b in ((2, 3), (2, 5), (3, 7), (5, 7), (7, 13)):
        for n in (315, 945, 3465, 15015):
            for kind in ("inert", "all"):
                yield f"cal-{a}-{b}-{kind}-n{n}", [a ** 2, b ** 2], [1, 1], \
                    [True, True], n, kind, None


def verify_census(record, specification):
    name, bases, coefficients, vary, n, kind, pool = specification
    expected = {"id": name, "bases": bases, "coefficients": coefficients,
                "vary": vary, "N": n, "filter": kind}
    if pool is not None:
        expected["prime_pool"] = pool
    require(record["instance"] == expected, f"wrong instance parameters: {name}")

    if pool is None:
        factors = record["factorization"]
        require(all(is_prime(p) and type(e) is int and e > 0 for p, e in factors),
                f"bad factorization entries: {name}")
        pool = [p for p, _ in factors]
        require(pool == sorted(set(pool)), f"repeated or unsorted factors: {name}")
        common = gcd(*(g ** n - 1 for g, varying in zip(bases, vary, strict=True) if varying))
        require(prod(p ** e for p, e in factors) == common == int(record["gcd"]),
                f"incomplete gcd factorization: {name}")
    else:
        require(record["gcd"] is None and record["factorization"] is None,
                f"unexpected gcd for restricted control: {name}")
        require(len(pool) == len(set(pool)) == 18 and all(is_prime(p) for p in pool),
                f"incorrect beta-line control pool: {name}")

    expected_primes = []
    for p in pool:
        if gcd(prod(bases + coefficients), p) != 1 or (kind == "inert" and p % 4 != 3):
            continue
        if any(pow(g, n, p) != 1 for g, varying in zip(bases, vary, strict=True) if varying):
            continue
        orders = [order(g, p, n if varying else p - 1)
                  for g, varying in zip(bases, vary, strict=True)]
        expected_primes.append({"p": p, "orders": orders})
    require(record["allowed_primes"] == expected_primes, f"wrong primes or orders: {name}")
    if name.startswith("negative-"):
        require(all(max(item["orders"]) < 16384 for item in expected_primes),
                f"Theorem A threshold premise failed: {name}")


def verify_bound(instance, bound):
    model, allowed = instance["instance"], instance["allowed_primes"]
    name = model["id"]
    require(model["vary"] == [True, True], f"unexpected bound dimension: {name}")
    require([row["p"] for row in bound["local_maxima"]] == [item["p"] for item in allowed],
            f"incomplete density census: {name}")
    g1, g2 = model["bases"]
    f1, f2 = model["coefficients"]
    total = Fraction()
    for item, claim in zip(allowed, bound["local_maxima"], strict=True):
        p = item["p"]
        h1, h2 = item["orders"]
        counts = Counter()
        for i in range(h1):
            first = f1 * pow(g1, i, p) % p
            for j in range(h2):
                counts[(first + f2 * pow(g2, j, p)) % p] += 1
        count = max(counts.values())
        require(count == claim["largest_fibre"] and h1 * h2 == claim["local_cells"],
                f"wrong maximum for {name}, p={p}")
        total += Fraction(count, h1 * h2)
    require([total.numerator, total.denominator] == bound["density"] and total < 1,
            f"unproved fibre bound: {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=ROOT)
    directory = parser.parse_args().directory
    controls = json_file(ROOT / "source_controls.json")
    records = json_file(directory / "instances.json")
    bounds = json_file(directory / "bounds.json")
    with (directory / "results.csv").open(encoding="utf-8", newline="") as table:
        rows = list(csv.DictReader(table))

    seen_bounds, seen_certificates = set(), set()
    for record, row, spec in zip(records, rows, expected_models(controls), strict=True):
        model, allowed = record["instance"], record["allowed_primes"]
        name, _, _, vary, n, _, _ = spec
        verify_census(record, spec)
        require(row["instance"] == name and int(row["allowed_primes"]) == len(allowed)
                and int(row["cells"]) == n ** sum(vary) and Decimal(row["seconds"]).is_finite()
                and Decimal(0) <= Decimal(row["seconds"]) <= Decimal(1200),
                f"wrong result metadata: {name}")

        if row["decision"] == "COVER":
            relative = f"certificates/{name}.json"
            require(row["certificate"] == relative, f"wrong certificate path: {name}")
            certificate = json_file(directory / relative)
            require(certificate["instance"] == model, f"certificate model does not match: {name}")
            verify(certificate)
            seen_certificates.add(relative)

            if name in controls:
                require(row["solver"] == "PySAT CaDiCaL 1.9.5", f"control not searched: {name}")
                pinned_path = f"certificates/{name}-pinned.json"
                pinned = json_file(directory / pinned_path)
                require(pinned["instance"] == model, f"pinned certificate model mismatch: {name}")
                expected_targets = []
                axis = vary.index(True)
                for p, h, r in controls[name]["prime_order_residue"]:
                    require(is_prime(p) and 0 <= r < h and order(model["bases"][axis], p, n) == h,
                            f"wrong order or residue in pinned witness: {name}, p={p}")
                    target = sum(f * pow(g, r if varying else 0, p)
                                 for f, g, varying in zip(model["coefficients"], model["bases"],
                                                           vary, strict=True)) % p
                    expected_targets.append([p, target])
                require(pinned["chosen"] == expected_targets, f"pinned target mismatch: {name}")
                verify(pinned)
                seen_certificates.add(pinned_path)
        elif row["decision"] == "UNSAT (exact fibre bound)":
            require(row["certificate"] == "bounds.json" and row["solver"] == "exact fibre count",
                    f"missing exact proof: {name}")
            verify_bound(record, bounds[name])
            seen_bounds.add(name)
        else:
            raise ValueError(f"unverified decision: {name}: {row['decision']}")

    paths = {p.relative_to(directory).as_posix() for p in (directory / "certificates").glob("*.json")}
    require(seen_bounds == set(bounds) and paths == seen_certificates, "extra or missing proof files")
    print(f"PASS {len(records)} instances, {len(seen_certificates)} COVER certificates, "
          f"{len(seen_bounds)} exact UNSAT proofs")


if __name__ == "__main__":
    main()
