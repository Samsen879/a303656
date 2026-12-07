"""Independently check the R1 head certificates and bounded output."""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import csv
from fractions import Fraction
import json
from math import prod
from pathlib import Path
import resource
import sys

import gmpy2
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
ACP = ROOT / "analysis/acp_wave2_2026_11_16/source/acp_packet"
X00 = ROOT / "analysis/wave4/codex/X00"


def factor_trial(n):
    factors = {}
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            n //= divisor
        divisor += 1
    if n > 1:
        factors[n] = 1
    return factors


def inert(p):
    return p > 3 and p % 4 == 3


def verify_order(base, p, h):
    assert h > 0 and (p - 1) % h == 0 and pow(base, h, p) == 1
    assert all(pow(base, h // q, p) != 1 for q in factor_trial(h))


def support(h3, h5):
    return sorted(factor_trial(h3 * h5))


def verify_head(head):
    n = 45045
    assert head["N"] == n and head["unfactored_cofactor"] == 1
    g = gmpy2.gcd(gmpy2.mpz(3) ** (2 * n) - 1, gmpy2.mpz(5) ** (2 * n) - 1)
    factors = head["factors"]
    assert int(head["gcd"]) == g == prod(p ** e for p, e in factors)
    assert [p for p, _ in factors] == sorted({p for p, _ in factors})
    assert all(e > 0 and factor_trial(p) == {p: 1} for p, e in factors)
    assert [r["p"] for r in head["rows"]] == [p for p, _ in factors if inert(p)]
    for row in head["rows"]:
        p, h3, h5 = (row[k] for k in ("p", "h3", "h5"))
        verify_order(9, p, h3)
        verify_order(25, p, h5)
        assert n % h3 == n % h5 == 0 and row["supp"] == support(h3, h5)


def direct_maxima(p, h3, h5):
    for c in ("00", "01", "10", "11"):
        a = np.array([pow(3, int(c[0]) + 2 * i, p) for i in range(h3)])
        b = np.array([pow(5, int(c[1]) + 2 * j, p) for j in range(h5)])
        counts = np.zeros(p, dtype=np.int64)
        step = max(1, 1_000_000 // h5)
        for offset in range(0, h3, step):
            sums = (a[offset:offset + step, None] + b) % p
            counts += np.bincount(sums.ravel(), minlength=p)
        assert counts.sum() == h3 * h5
        yield c, Fraction(int(counts.max()), h3 * h5)


def check_head(out):
    head = json.loads((out / "head_45045.json").read_text())
    verify_head(head)
    for row in head["rows"]:
        assert {c: Fraction(w) for c, w in row["weights"].items()} == dict(
            direct_maxima(row["p"], row["h3"], row["h5"]))
    missing = deepcopy(head)
    missing["rows"].pop()
    bad_order = deepcopy(head)
    bad_order["rows"][0]["h3"] *= 3
    composite = deepcopy(head)
    composite["factors"][0] = [8, 1]
    composite["factors"].sort()
    for bad in (missing, bad_order, composite):
        try:
            verify_head(bad)
        except AssertionError:
            continue
        raise AssertionError("bad head certificate passed")
    print("PASS head gcd, prime factors, orders and direct weights, with three corrupted controls",
          flush=True)


def check_small_lists(out):
    source = json.loads((ACP / "certs/catalogue_B32768.json").read_text())
    sys.set_int_max_str_digits(0)
    rows = source["rows"]
    assert source["B"] == 32768 and len(rows) == source["n_primes_in_G"]
    assert len({r["p"] for r in rows}) == len(rows)
    assert prod(r["p"] ** r["e_in_G"] for r in rows) == int(source["G"])
    limits = (512, 2048, 16384, 32768)
    expected = {y: [] for y in limits}
    for r in rows:
        p = r["p"]
        assert factor_trial(p) == {p: 1} and r["e_in_G"] > 0
        if inert(p):
            h3, h5 = r["h3"], r["h5"]
            verify_order(9, p, h3)
            verify_order(25, p, h5)
            assert h3 % 2 and h5 % 2 and max(h3, h5) < 32768
            for y in limits:
                if max(h3, h5) < y:
                    expected[y].append((p, h3, h5, *support(h3, h5)))
    for y in limits:
        with (out / "small_order_lists" / f"H_lt_{y}.csv").open() as stream:
            actual = [(int(r["p"]), int(r["h3"]), int(r["h5"]), *map(int, r["supp"].split()))
                      for r in csv.DictReader(stream)]
        assert actual == sorted(expected[y])
    assert len(expected[32768]) == source["n_inert"]
    print("PASS ACP gcd factor product, primality, inert orders and four strict cutoffs",
          [len(expected[y]) for y in limits], flush=True)


def rebuild_acp_gcd():
    source = json.loads((ACP / "certs/catalogue_B32768.json").read_text())
    def product(base, lo, hi):
        if hi - lo == 1:
            return base ** (2 * lo + 1) - 1
        mid = (lo + hi) // 2
        return product(base, lo, mid) * product(base, mid, hi)
    n = source["B"] // 2
    assert gmpy2.gcd(product(gmpy2.mpz(9), 0, n),
                     product(gmpy2.mpz(25), 0, n)) == gmpy2.mpz(source["G"])
    print("PASS ACP product gcd independently rebuilt", flush=True)


def check_mass(out):
    summary = json.loads((out / "masses_10000000.json").read_text())
    scale = summary["integer_interval_denominator"]
    assert summary["X"] == 10_000_000 and summary["exact_through"] == 200_000
    sys.set_int_max_str_digits(100_000)
    counts = Counter()
    rounds = defaultdict(set)
    sentinel = {("top", 3), ("top_pp", 9)}
    inputs = defaultdict(list)
    with (X00 / "periods_10000000.tsv").open() as stream:
        for p, h3, h5, top, top_pp, h in csv.reader(stream, delimiter="\t"):
            if p == "p":
                continue
            counts[int(top), int(h).bit_length() - 1] += 1
            for order, k in (("top", int(top)), ("top_pp", int(top_pp))):
                rounds[order].add(k)
                if (order, k) in sentinel:
                    inputs[order, k].append(tuple(map(int, (p, h3, h5, h))))
    with (out / "joint_counts.csv").open() as stream:
        rows = [(int(r["top"]), int(r["j"]), int(r["count"])) for r in csv.DictReader(stream)]
    assert rows == sorted((k, j, n) for (k, j), n in counts.items())
    assert sum(counts.values()) == summary["inert_count"]
    expected = {}
    for (order, k), primes in inputs.items():
        for p, h3, h5, h in primes:
            values = (direct_maxima(p, h3, h5) if p <= 200_000 else
                      ((c, Fraction(1, h)) for c in ("00", "01", "10", "11")))
            for c, w in values:
                key = order, k, c
                expected[key] = expected.get(key, Fraction()) + w
    totals = defaultdict(lambda: [0, 0])
    seen = set()
    with (out / "profile.csv").open() as stream:
        for r in csv.DictReader(stream):
            order, k, c = r["order"], int(r["k"]), r["class"]
            value = Fraction(r["M_c"])
            key = order, k, c
            assert key not in seen and value > 0 and k * value == Fraction(r["k_M_c"])
            seen.add(key)
            if (order, k) in sentinel:
                assert value == expected[key]
            terms = {"sum": value, "sum_sq": value ** 2}
            terms.update((f"tail_sq_gt_{t}", value ** 2) for t in (13, 31, 100, 1000) if k > t)
            for name, term in terms.items():
                directed = totals[order, c, name]
                directed[0] += term * scale // 1
                directed[1] -= -term * scale // 1
    assert seen == {(order, k, c) for order, ks in rounds.items() for k in ks
                    for c in ("00", "01", "10", "11")}
    published = {(order, c, name): interval
                 for order, classes in summary["aggregates"].items()
                 for c, measurements in classes.items()
                 for name, interval in measurements.items()}
    assert totals == published
    for c in ("00", "01", "10", "11"):
        prime, power = (totals[order, c, "sum"] for order in ("top", "top_pp"))
        assert max(prime[0], power[0]) <= min(prime[1], power[1])
    print("PASS joint rows, profile, all interval aggregates and two independently counted rounds",
          flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--acp-gcd", action="store_true", help="rebuild the ACP product gcd")
    args = parser.parse_args()
    if args.acp_gcd:
        rebuild_acp_gcd()
    else:
        check_head(args.out)
        check_small_lists(args.out)
        check_mass(args.out)
    print("peak RSS KiB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
