#!/usr/bin/env python3
"""Replay the native controls and the exact and bounded width examples."""

import argparse
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from math import lcm, prod
from pathlib import Path

from clock_width import (Gate, eliminate, elimination_plan, exact_exclusion,
                         make_certificate, pair_weight, strip_private_digits,
                         verify_certificate)
from native_727 import QuotientRow, intersection, native_profiles, project_clock
from seven_prime import PRIMES, derive_clock, native_q, require


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "native_727.py": "80dc43ae058ebdc9ff2590f793de3a823260a8baeee57a376c83fd1b2ad0e610",
    "seven_prime.py": "ecf31b97c36b1a1a916d25c20b3ba6a0ee57d3eebfc25f1342c5f2fa68cc844a",
}
CRT_PRIMES = (2, 3, 5, 7, 11, 13)


@lru_cache(maxsize=None)
def reduced_exclusion(gates):
    return eliminate(gates, elimination_plan(gates))


def original_label_ie(gates):
    """Independent weighted count by the prior label-based CRT solver."""
    rows = tuple(QuotientRow(g.modulus, g.slope, g.labels) for g in gates)
    return sum((-1)**(size-1)*intersection(subset, weighted=True)
               for size in range(1, len(rows)+1) for subset in combinations(rows, size))


def brute(gates, row=None):
    period = lcm(*(g.modulus for g in gates))
    lookup = [(g.modulus, g.slope, dict(g.labels)) for g in gates]
    rows = range(period) if row is None else (row,)
    survival = sum(prod(1-labels.get((a*u+v) % modulus, Fraction(0))
                        for modulus, a, labels in lookup)
                   for u, v in product(rows, range(period)))
    return 1-Fraction(survival, len(rows)*period)


def native_case():
    for name, digest in DEPENDENCIES.items():
        require(sha256((HERE/name).read_bytes()).hexdigest() == digest,
                f"pinned native dependency {name}")
    clocks = tuple(derive_clock(p) for p in (*PRIMES, 727))
    old, added = clocks[:4], clocks[4:]
    M = lcm(*(clock.period for clock in old))
    quotient_orders, tables = zip(*(project_clock(clock, M) for clock in added))
    require(M == 1584 and quotient_orders == (14, 83, 23, 91), "pinned quotient data")
    pair = tuple(tables[i](31 % added[i].period) for i in (0, 3))
    roots = tuple(Gate(row.modulus, row.slope, tuple((r, 1) for r, _ in row.labels))
                  for row in pair)
    weighted = tuple(Gate(row.modulus, row.slope, row.labels) for row in pair)
    reduced = strip_private_digits(weighted)
    require([g.modulus for g in reduced] == [7, 7], "only the shared 7-coordinate remains")
    require(elimination_plan(reduced).largest_bag == 49, "native rectangular bag")
    require(elimination_plan(reduced, 7).largest_bag == 7, "native row bag")
    require(pair_weight(*roots, fixed_u=7) == Fraction(1, 91)
            and pair_weight(*roots, fixed_u=1) == 0
            and pair_weight(*roots) == Fraction(1, 637), "native joint-root control")
    for u, overlap in ((7, Fraction(1, 91)), (1, Fraction(0)), (None, Fraction(1, 637))):
        rho1, rho2 = (added[i].odd_probability for i in (0, 3))
        exact = (rho1/7 + rho2/91) - rho1*rho2*overlap
        require(exact == exact_exclusion(weighted, u) == brute(weighted, u),
                "private-digit factorization and native quotient negative control")
        if u is not None:
            require(exact != (rho1/7+rho2/91-rho1*rho2/637),
                    "independence substitution must fail on each selected native row")
        certificate = make_certificate(weighted, table_budget=0, leaf_budget=1,
                                       pair_budget=1, fixed_u=u)
        require(verify_certificate(weighted, certificate, u) == (exact, exact),
                "two-gate certificate must be sharp")
    require([native_q(11088, 77647, p*p) for p in (223, 727)] == [42370, 291527],
            "native valuation-one address")
    print("PASS native 223/727 finite grid and incompatible row; 49 rectangular or 7 row states")

    profiles = native_profiles(old, added, M, tables)
    prior_survival = new_survival = Fraction(0)
    denominator = M*M*prod(gate.p+1 for gate in old[2:])
    for rows, multiplicity in profiles.items():
        gates = tuple(Gate(row.modulus, row.slope, row.labels) for row in rows)
        weight = Fraction(multiplicity, denominator)
        prior_survival += weight*(1-reduced_exclusion(strip_private_digits(gates[:-1])))
        new_survival += weight*(1-reduced_exclusion(strip_private_digits(gates)))
    before, after = 1-prior_survival, 1-new_survival
    require((before, after) ==
            (Fraction(9867084317489899, 26067872019087360),
             Fraction(3294472486645412593127, 8634721927602497126400)),
            "native seven- and eight-gate totals")
    print(f"PASS native rectangular exclusions {before} and {after}")


def mixed_powers():
    gates = (Gate(12, 2, ((0, 1), (3, Fraction(2, 3)))),
             Gate(18, 3, ((2, Fraction(1, 3)), (8, Fraction(4, 5)))),
             Gate(20, 1, ((0, Fraction(1, 4)), (7, Fraction(3, 4)))),
             Gate(1, 0, ((0, Fraction(1, 8)),)))
    require([g.modulus for g in strip_private_digits(gates)] == [12, 6, 4, 1],
            "second-highest exponent compression")
    for u in (None, 7):
        exact = brute(gates, u)
        require(exact_exclusion(gates, u) == exact, "mixed powers against complete grid")
        coarse = make_certificate(gates, table_budget=0, leaf_budget=1, pair_budget=1, fixed_u=u)
        fine = make_certificate(gates, table_budget=80, leaf_budget=16, pair_budget=6, fixed_u=u)
        low, high = verify_certificate(gates, coarse, u)
        a, b = verify_certificate(gates, fine, u)
        require(low <= a <= exact <= b <= high, "mixed-power interval test")
        forged = {**fine, "bounds": ["0", "0"]}
        try:
            verify_certificate(gates, forged, u)
        except ValueError:
            pass
        else:
            raise ValueError("forged bounds were accepted")
    print("PASS unequal prime-power layers and weighted certificates against complete grids")


def low_width():
    primes = CRT_PRIMES
    moduli = (primes[0], *(a*b for a, b in zip(primes, primes[1:])), primes[-1])
    gates = tuple(Gate(m, i+1, ((0, Fraction(2, 3)), (1, Fraction(3, 5))))
                  for i, m in enumerate(moduli))
    reduced = strip_private_digits(gates)
    plan = elimination_plan(reduced)
    value = eliminate(reduced, plan)
    require(plan.width == 1 and plan.largest_bag == 20449, "path bag bound")
    require(value == original_label_ie(gates), "width-one result versus original-label CRT")
    print(f"PASS synthetic path: full grid {prod(primes)**2}, width 1, largest bag {plan.largest_bag}")


def dense_gates():
    period = prod(CRT_PRIMES)
    return tuple(Gate(period//CRT_PRIMES[i % len(CRT_PRIMES)], 2*i+1,
                      ((0, Fraction(2+i % 5, 7)), (17*i+1, Fraction(1+i % 3, 8))))
                 for i in range(18))


def describe(gates):
    return [{"modulus": g.modulus, "slope": g.slope,
             "labels": [[r, str(weight)] for r, weight in g.labels]} for g in gates]


def generate_density_certificate():
    gates = dense_gates()
    budgets = {"table_budget": 3000, "leaf_budget": 4, "pair_budget": 153}
    return {
        "domain": "uniform rectangular quotient addresses",
        "gates": describe(gates),
        "budgets": budgets,
        "certificate": make_certificate(gates, **budgets),
    }


def dense_certificate(fixture):
    gates = dense_gates()
    plan = elimination_plan(strip_private_digits(gates))
    require(plan.width == 5 and plan.largest_bag == 901800900
            and plan.table_work > fixture["budgets"]["table_budget"], "dense budget gate")
    require(fixture == generate_density_certificate(), "recorded certificate matches the generator")
    certificate = fixture["certificate"]
    require(certificate["tree"]["kind"] == "split", "certificate exercises conditioning")
    lo, hi = verify_certificate(gates, certificate,
                                max_table_work=fixture["budgets"]["table_budget"])
    coarse = make_certificate(gates, **{**fixture["budgets"], "leaf_budget": 1})
    old_lo, old_hi = verify_certificate(gates, coarse)
    require(old_lo <= lo <= hi <= old_hi and hi-lo < old_hi-old_lo,
            "conditioning must strictly tighten this example")
    print(f"PASS synthetic dense component: width {plan.width}, largest bag {plan.largest_bag}")
    print(f"PASS certified exclusion [{lo}, {hi}]")
    print(f"PASS interval width reduced from {float(old_hi-old_lo):.9g} to {float(hi-lo):.9g}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit-certificate", action="store_true",
                        help="print the deterministic synthetic certificate")
    args = parser.parse_args()
    if args.emit_certificate:
        print(json.dumps(generate_density_certificate(), indent=2))
        return
    mixed_powers()
    low_width()
    dense_certificate(json.loads((HERE/"certificate.json").read_text()))
    native_case()


if __name__ == "__main__":
    main()
