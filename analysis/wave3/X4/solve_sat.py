#!/usr/bin/env python3
"""Encode one covering problem as clauses and use CaDiCaL 1.9.5."""

from itertools import product
import json
from math import lcm
import sys

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical195


def main():
    model, allowed = json.load(sys.stdin)
    varying = model["vary"]
    tables, all_variables = {}, {}
    var_ids = IDPool()
    with Cadical195() as solver:
        solver.configure({"seed": 0})
        for item in allowed:
            p = item["p"]
            tables[p] = [
                [f * pow(g, i, p) % p for i in range(h if varies else 1)]
                for f, g, h, varies in zip(
                    model["coefficients"], model["bases"], item["orders"], varying, strict=True
                )
            ]
            targets = sorted({sum(terms) % p for terms in product(*tables[p])})
            all_variables[p] = {target: var_ids.id((p, target)) for target in targets}
            solver.append_formula(CardEnc.atmost(
                list(all_variables[p].values()), bound=1,
                vpool=var_ids, encoding=EncType.seqcounter,
            ).clauses)

        lengths = [
            lcm(*(len(tables[p][axis]) for p in tables))
            for axis in range(len(varying))
        ]
        for cell in product(*(range(length) for length in lengths)):
            solver.add_clause([
                all_variables[p][sum(table[i % len(table)]
                                     for table, i in zip(tables[p], cell, strict=True)) % p]
                for p in tables
            ])

        stats = {
            "decision_variables": sum(len(variables) for variables in all_variables.values()),
            "cnf_variables": solver.nof_vars(),
            "cnf_clauses": solver.nof_clauses(),
        }
        if solver.solve():
            chosen = [var_ids.obj(v) for v in solver.get_model() if v > 0 and var_ids.obj(v)]
            print(json.dumps({"decision": "COVER", "chosen": sorted(chosen), **stats}))
        else:
            print(json.dumps({"decision": "UNSAT (solver claim, no proof log)", **stats}))


if __name__ == "__main__":
    main()
