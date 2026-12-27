#!/usr/bin/env python3
"""Deterministic tests of the Part 2 native and exact FFT kernels."""
import argparse
import csv
from itertools import product
from math import gcd
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fibrekit as fk
from x00p2_cnf import Formula, maximum, native_model, sequential, tables
from x00p2_fft import MODULUS, ROOT, fibre_counts
from x00p2_verify_cover import verify


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_periods(binary):
    def rows(high, low, primes):
        result = subprocess.check_output([binary, str(high), str(low)], text=True)
        lines = result.splitlines()
        require(lines[0] == "p\th3\th5\ttop\ttop_pp\tH", "period header")
        expected = [(p, *fk.periods(p), fk.top_prime(p), fk.top_prime_power(p),
                     max(fk.periods(p))) for p in primes]
        require([tuple(map(int, row)) for row in csv.reader(lines[1:], delimiter="\t")] == expected,
                f"period mismatch on [{low}, {high}]")
        print(f"PASS all {len(expected)} period rows on [{low}, {high}]")

    rows(10**6, 7, fk.inert_primes(7, 10**6))
    # Cross two high segments and exercise the largest allowed X.
    low = 999_730_017
    rows(10**9, low, (p for p in range(low + (3 - low) % 4, 10**9 + 1, 4) if fk.is_inert(p)))
    rows(6, 0, ())
    require(subprocess.run([binary, "1000000001"], capture_output=True).returncode == 2,
            "reject X beyond the kernel bound")


def check_counts(binary):
    def direct(p, c):
        return list(map(int, subprocess.check_output([binary, str(p), *map(str, c)]).splitlines()))

    fk._np = None
    require(pow(ROOT, MODULUS - 1, MODULUS) == 1
            and all(pow(ROOT, (MODULUS - 1) // q, MODULUS) != 1 for q in (2, 7, 17)),
            "primitive root")
    count = 0
    for p in fk.inert_primes(7, 2000):
        for c in fk.CLASSES:
            reference = fk.fibre_counts(p, c)
            require(fibre_counts(p, c) == reference, f"FFT mismatch for {p}, {c}")
            require(direct(p, c) == reference, f"direct C mismatch for {p}, {c}")
            count += 1
    print(f"PASS exact FFT and direct C against frozen direct Python on {count} prime-class pairs")

    for p in (999_979, 999_983):
        for c in fk.CLASSES:
            h3, h5 = fk.periods(p)
            actual = direct(p, c)
            require(len(actual) == p and sum(actual) == h3 * h5
                    and min(actual) >= 0 and max(actual) <= min(h3, h5),
                    f"large direct conservation for {p}, {c}")
            for z in (0, 1, 2, p // 2, p - 1):
                require(actual[z] == len(fk.fibre(p, c, z)), f"direct point check at {p}, {c}, {z}")
    print("PASS large direct C at 999979 and 999983, all classes, 40 exact point checks and conservation")


def eval_formula(clauses, model):
    return all(any((lit > 0) == model[abs(lit) - 1] for lit in clause) for clause in clauses)


def check_cover():
    for n in range(1, 7):
        clauses = list(sequential(list(range(1, n + 1)), range(n + 1, 2 * n)))
        for choices in product((False, True), repeat=n):
            satisfiable = any(eval_formula(clauses, choices + aux)
                              for aux in product((False, True), repeat=n-1))
            require(satisfiable == (sum(choices) <= 1), f"sequential AMO at size {n}")

    # At p=7 the 00 model needs more than one target. Dropping AMO gives
    # the adverse false-SAT control, using the same cell clauses.
    instance = native_model("00", [7])
    f = Formula(list(tables(instance)))
    clauses = list(f.clauses())
    require(len(clauses) == f.nclauses and len(clauses[-f.cells:]) == 9, "native clause count")
    require(not any(eval_formula(clauses, v) for v in product((False, True), repeat=f.nvars)),
            "native single-prime formula must be UNSAT")
    require(eval_formula(clauses[-f.cells:], (True,) * f.nvars), "adverse AMO removal")
    require(f.targets[7] == {z: i for i, z in enumerate(
        (z for z, count in enumerate(fk.fibre_counts(7, (0, 0))) if count), 1)}, "attainable targets")

    model = dict(bases=[4, 25], coefficients=[1, 1], vary=[True, True],
                 filter="all", prime_pool=[3])
    f = Formula(list(tables(model)))
    require(eval_formula(list(f.clauses()), (True,)), "constant-fibre model SAT")
    require(verify(model, f.chosen([1])) == (1, 1), "constant-fibre witness")
    for bad in ([], [[3, 0]], [[3, 2], [3, 2]], [[7, 2]]):
        try:
            verify(model, bad)
        except ValueError:
            pass
        else:
            raise ValueError(f"verifier accepted malformed or noncovering witness {bad}")
    for p in (43, 103):
        for c in fk.CLASSES:
            [(p, axes)] = list(tables(native_model("".join(map(str, c)), [p])))
            require(gcd(*map(len, axes)) > 1 and max(fk.fibre_counts(p, c)) == maximum(p, axes),
                    "local maximum")
    require(list(Formula([]).clauses()) == [()], "empty prime pool")
    print("PASS sequential AMO truth tables, SAT and UNSAT controls, and witness mutations")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path)
    args = parser.parse_args()
    check_periods(args.build / "x00p2_periods")
    check_counts(args.build / "x00p2_direct")
    check_cover()


if __name__ == "__main__":
    main()
