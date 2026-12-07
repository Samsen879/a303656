"""Check artifact identity, pinned overlaps, endpoint orders and aggregate arithmetic."""
import argparse
import csv
from fractions import Fraction
from itertools import groupby, zip_longest
import json
from math import isqrt
from pathlib import Path
import resource
import subprocess
import sys
import time

from read_data import JOINT, SCALE, profiles, records
from run import digest

WAVE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WAVE / "tools"))
import fibrekit as fk

THRESHOLDS = (13, 31, 100, 1000)
R1 = WAVE / "codex/X05"


def require(condition, why):
    if not condition:
        raise ValueError(why)


def pinned(directory, manifest):
    r1 = json.loads((R1 / "masses_10000000.json").read_text())
    expected = WAVE / "codex/X00/periods_10000000.tsv"
    first = manifest["kernel_tsv_shards"][0]
    require(first["sha256"] == r1["periods_sha256"] == digest(expected), "X00 row stream mismatch")
    if manifest["x"] != 10**7:
        return
    sys.set_int_max_str_digits(100_000)
    with (R1 / "profile.csv").open() as stream:
        reference = csv.DictReader(stream)
        for order in ("top", "top_pp"):
            for k, _, bounds in profiles(directory, order):
                for c, (lo, hi) in zip(("00", "01", "10", "11"), bounds):
                    r = next(reference)
                    value = Fraction(r["M_c"]) * SCALE
                    require((r["order"], int(r["k"]), r["class"]) == (order, k, c)
                            and lo <= value <= hi, f"R1 exact profile mismatch: {order} {k} {c}")
        require(next(reference, None) is None, "trailing pinned profile rows")
    with (R1 / "joint_counts.csv").open() as stream:
        ref = (tuple(map(int, row.values())) for row in csv.DictReader(stream))
        for actual, expected in zip_longest(records(directory, "joint", JOINT), ref):
            require(actual == expected, "R1 joint count mismatch")


def expected_endpoints(lo, hi):
    marked = bytearray(hi - lo + 1)
    for q in fk.primes_upto(isqrt(hi)):
        start = max(q*q, -(-lo // q) * q)
        if start <= hi:
            marked[start-lo::q] = b"\x01" * ((hi-start) // q + 1)
    for p in range(lo + (3 - lo) % 4, hi + 1, 4):
        if p < 7 or marked[p - lo]:
            continue
        h3, h5 = fk.periods(p)
        powers = [(q, q**e) for h in (h3, h5) for q, e in fk.factorize(h).items()]
        yield p, h3, h5, max(q for q, _ in powers), max(v for _, v in powers), max(h3, h5)


def endpoint_checks(kernel, x):
    frontier = {}
    for lo, hi in ((199_501, 200_500), (x - 9999, x)):
        actual = subprocess.check_output([kernel, str(hi), str(lo)], text=True)
        lines = actual.splitlines()
        require(lines[0] == "p\th3\th5\ttop\ttop_pp\tH", "endpoint header mismatch")
        rows = [tuple(map(int, line.split("\t"))) for line in lines[1:]]
        reference = list(expected_endpoints(lo, hi))
        require(rows == reference, f"endpoint mismatch {lo}..{hi}")
        if hi == x:
            for p, _, _, top, power, h in reference:
                # For odd k > X/4, the only possible inert prime with k
                # dividing an order is p=2*k+1. No prime power can exceed k.
                if 4 * top > x:
                    require(top == power == h and p == 2 * top + 1, "frontier singleton")
                    frontier[top] = h
        print(f"PASS independent endpoint {lo}..{hi}, {len(rows)} rows", flush=True)
    require(frontier, "endpoint sample has no isolated rounds")
    return frontier


def bounds_from_profile(directory, order, count, frontier):
    joint = groupby(records(directory, "joint", JOINT), key=lambda row: row[0]) if order == "top" else None
    totals = [[[0, 0] for _ in range(6)] for _ in range(4)]
    # Accumulate class 00 across every round, and only the integer differences
    # for the other classes when a round actually has a parity correction.
    last, actual_count = 0, 0
    seen = set()
    for k, n, bounds in profiles(directory, order):
        require(last < k and n > 0, "round ordering or count")
        last = k
        actual_count += n
        if joint is not None:
            k_joint, entries = next(joint)
            previous_j, total = -1, 0
            for _, j, size in entries:
                require(previous_j < j < 30 and size > 0, "histogram order or count")
                if k in frontier:
                    require(j == frontier[k].bit_length() - 1 and size == 1, "endpoint joint bin")
                previous_j = j
                total += size
            require(k_joint == k and total == n, "joint and profile row count mismatch")
        if k in frontier:
            h = frontier[k]
            require(n == 1 and bounds == ((SCALE // h, -(-SCALE // h)),) * 4,
                    "independent endpoint mass")
            seen.add(k)
        base = bounds[0]
        base_sq = (base[0] * base[0] // SCALE, -(-base[1] * base[1] // SCALE))
        metrics = 2 + sum(k > t for t in THRESHOLDS)
        for c, (lo, hi) in enumerate(bounds):
            if c and (lo, hi) == base:
                continue
            require(0 < lo <= hi and hi - lo <= n, "invalid round interval")
            sq = (lo * lo // SCALE, -(-hi * hi // SCALE))
            totals[c][0][0] += lo - (base[0] if c else 0)
            totals[c][0][1] += hi - (base[1] if c else 0)
            for m in range(1, metrics):
                totals[c][m][0] += sq[0] - (base_sq[0] if c else 0)
                totals[c][m][1] += sq[1] - (base_sq[1] if c else 0)
    require(seen == frontier.keys(), "missing endpoint mass rounds")
    require(actual_count == count and (joint is None or next(joint, None) is None), "inert count mismatch")
    for cls in totals[1:]:
        for target, base in zip(cls, totals[0]):
            target[0] += base[0]
            target[1] += base[1]
    return totals


def check(directory, kernel, earlier):
    manifest = json.loads((directory / "manifest.json").read_text())
    x = manifest["x"]
    summary = json.loads((directory / "masses.json").read_text())
    require(x == summary["X"] and summary["scale"] == SCALE and summary["exact_through"] == 200_000
            and summary["exact_count"] == 9005, "summary provenance")
    require(summary["crude_count"] == summary["inert_count"] - summary["exact_count"], "crude count")
    for i, receipt in enumerate(manifest["kernel_tsv_shards"]):
        require((receipt["lo"], receipt["hi"]) == (i*10**7 + 1, (i+1)*10**7), "input shard boundaries")
    require(len(manifest["kernel_tsv_shards"]) == x // 10**7, "input shard coverage")
    require(sum(r["rows"] for r in manifest["kernel_tsv_shards"]) == summary["inert_count"], "input count")
    for name, record in manifest["products"].items():
        path = directory / name
        require(path.stat().st_size == record["bytes"] and digest(path) == record["sha256"], name)
    if earlier:
        old = json.loads(earlier.read_text())
        n = len(old["kernel_tsv_shards"])
        require(old["kernel_tsv_shards"] == manifest["kernel_tsv_shards"][:n]
                and old["exact_prefix_sha256"] == manifest["exact_prefix_sha256"], "overlap differs")
    pinned(directory, manifest)
    frontier = endpoint_checks(kernel, x)
    for order in ("top", "top_pp"):
        require(bounds_from_profile(directory, order, summary["inert_count"], frontier) == summary["orders"][order],
                f"invalid {order} aggregate")
    print("PASS artifact hashes, exact overlaps, row counts and both interval aggregates", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("kernel", type=Path)
    parser.add_argument("--earlier", type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    check(args.directory, args.kernel, args.earlier)
    child = resource.getrusage(resource.RUSAGE_CHILDREN)
    own = resource.getrusage(resource.RUSAGE_SELF)
    cpu = child.ru_utime + child.ru_stime + own.ru_utime + own.ru_stime
    print(f"checker wall_s={time.monotonic()-start:.3f} cpu_s={cpu:.3f} "
          f"peak_rss_kib={own.ru_maxrss} max_child_rss_kib={child.ru_maxrss}")
