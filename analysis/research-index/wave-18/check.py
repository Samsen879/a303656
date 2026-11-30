#!/usr/bin/env python3
"""Verify Wave 18 offline; --replay-light also needs Node.js."""
import argparse
from ast import literal_eval
from collections import Counter, defaultdict
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
P = 11
PYTHON = ["python3", "-I", "-S", "-B"]
BATCH = "sources/972/"
INPUTS = [BATCH + "remaining20_5.out", BATCH + "remaining20_9.out"]
ENTRYPOINTS = {
    "967": PYTHON + ["sources/967/replay.py"],
    "968": PYTHON + ["sources/968/replay.py"],
    "969-raw": PYTHON + ["sources/969/verify_raw.py", "sources/969/replay-output.txt"],
    "970": ["node", "sources/970/replay.mjs"],
    "971": PYTHON + ["sources/971/replay.py"],
    "972-raw": PYTHON + [BATCH + "raw_remaining20.py", *INPUTS],
    "972-merge": PYTHON + [
        BATCH + "merge_j9_13.py", *INPUTS, BATCH + "new_keys13_thick.out",
        BATCH + "new_keys13_thin.out", BATCH + "thin88_keys13.out",
    ],
}
TOTAL = re.compile(r"TOTAL (\([^()]+\)) \([^()]+\) ((?:\d+ ){4})[0-9a-f]{64}")
CLASS = re.compile(r"CLASS (\([^()]+\)) (.+) (\d+)")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(rows):
    return sha256((json.dumps(rows, separators=(",", ":")) + "\n").encode()).hexdigest()


def verify_sources(index, manifest):
    entries = index["sources"] + index["upstream"]
    baseline = index["baseline"]
    require(baseline in entries and baseline["pr"] == manifest["baseline_pr"] == 787
            and baseline["head"] == manifest["baseline_head"], "wrong anchor")
    require(set(index["prs"]) == set(manifest["results"]) | {"787"}, "wrong PR selection")
    require(len({row["file"] for row in entries}) == len(entries), "duplicate files")
    heads = {}
    for row in entries:
        data = read(row["file"])
        blob = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        require(blob == row["blob"], f"wrong blob {row['file']}")
        heads.setdefault(row["pr"], set()).add(row["head"])
    require(all(len(values) == 1 for values in heads.values()), "inconsistent heads")
    for pr, record in index["prs"].items():
        require(record["number"] == int(pr) and heads[int(pr)] == {record["head"]},
                f"wrong head for #{pr}")
    for edge in index["edges"]:
        require(edge["source"] in heads and str(edge["target"]) in manifest["results"],
                f"unpinned dependency {edge}")
    old = {pin["pr"]: dict(pin["selected_pr_files"]) for pin in index["dependency_pr_files"]}
    for filename, upstream in (("new_keys13_thick.out", 947), ("new_keys13_thin.out", 947),
                               ("thin88_keys13.out", 953)):
        own = next(entry["blob"] for entry in entries if entry["file"] == BATCH + filename)
        unchanged = next(blob for path, blob in old[upstream].items()
                         if Path(path).name == filename)
        require(own == unchanged, f"prior receipt changed: {filename}")
    return len(entries)


def parse_totals(lines):
    totals = {}
    for line in lines:
        if line.startswith("TOTAL "):
            row = TOTAL.fullmatch(line)
            require(row is not None, f"malformed TOTAL: {line}")
            key = literal_eval(row[1])
            require(key not in totals, f"duplicate TOTAL: {key}")
            totals[key] = tuple(map(int, row[2].split()))
    return totals


def verify_batch(family, batch):
    lines = read(BATCH + f"remaining20_{family}.out").decode().splitlines()
    totals = parse_totals(lines)
    groups = defaultdict(Counter)
    for line in lines:
        if line.startswith("CLASS "):
            row = CLASS.fullmatch(line)
            require(row is not None, f"malformed CLASS: {line}")
            key = literal_eval(row[1])
            term = literal_eval(row[2])
            multiplicity = int(row[3])
            require(term not in groups[key] and multiplicity > 0, f"duplicate/empty CLASS: {key}")
            groups[key][term] = multiplicity
    excluded = {5: 8, 9: 0}[family]
    expected = {(i, (7-i) % P, (2-4*i) % P, (2-3*i) % P, 5) if family == 5
                else (i, (5-i) % P, (4-4*i) % P, -3*i % P, 9)
                for i in range(P) if i != excluded}
    require(expected == set(totals) == set(groups), f"K{family} wrong key set")
    charts = 0
    summary = []
    for key, rows in sorted(groups.items()):
        n = live = n12 = n13 = 0
        for (ranks, dimension, degree, sizes, weight), mult in rows.items():
            require(weight == P**(25-3*ranks[0]-2*ranks[1]-ranks[2]),
                    f"K{family} wrong weight: {key}")
            n += mult
            live += mult * bool(sizes)
            n12 += mult * weight * P**(dimension+sum(ranks)-5)
            n13 += mult * weight * sum(count * P**dim for dim, count in sizes)
        stats = (n, live, n12, n13)
        require(stats == totals[key] == (1221, batch["live_per_key"], batch["n12_per_key"],
                                         batch["n13_per_key"]), f"K{family} wrong count: {key}")
        charts += n
        summary.append((key, stats, sorted(rows.items())))
    require(len(totals) == batch["keys"] and charts == batch["charts"], f"K{family} coverage")
    partition = digest(summary)
    require(partition == batch["partition_sha256"]
            and lines[-2] == f"PARTITION {len(totals)} {partition}", f"K{family} partition digest")
    require(lines[-1] == f"LEDGER {charts} {batch['dense_ledger_sha256']}",
            f"K{family} dense digest readback")
    return totals


def verify_p13(result):
    rows = {}
    for family, batch in result["batches"].items():
        rows.update(verify_batch(int(family), batch))
    require(len(rows) == result["new_keys"] == 20
            and sum(x[0] for x in rows.values()) == result["new_candidate_charts"] == 24420,
            "wrong new batch coverage")
    for name in ("new_keys13_thick.out", "new_keys13_thin.out"):
        prior = parse_totals(read(BATCH + name).decode().splitlines())
        require(not set(rows).intersection(prior), "old keys overlap new keys")
        rows.update(prior)
    for line in read(BATCH + "thin88_keys13.out").decode().splitlines():
        if line.startswith("ROW29 "):
            key = literal_eval(line[6:line.index(")")+1])
            require(key not in rows, "duplicate thin key")
            rows[key] = (1, 0, P**30, 0)
    # The #893 anchor counts the previously published thick K5(8) key.
    k58 = (8, 10, 3, 0, 5)
    require(k58 not in rows, "#893 key supplied twice")
    rows[k58] = (1221, 211, P**33, 231*P**33)
    prior_counts = {}
    for i, j, e in product(range(P), repeat=3):
        key = i, j, (3*j-i+2*e+4) % P, (7-5*i-2*j+4*e) % P, e
        c = (i+j) % P
        prior_counts[key] = {(5, 7): P**33, (9, 5): 21*P**33}.get(
            (e, c), P**30 if e == 5 and c != 4 else 0)
    active = {key for key, n in prior_counts.items() if n}
    require(digest(sorted(prior_counts.items())) == result["p12_sha256"]
            and active == set(rows) and all(t[2] == prior_counts[k] for k, t in rows.items()),
            "p12 active-set mismatch")
    counts = Counter(t[-1] for t in rows.values())
    require(counts == {0: result["extinct_p13"], 231*P**33: 11, 21*P**36: 11}
            and len(active) == result["active_p12"] == 121
            and len(rows)-counts[0] == result["live_p13"] == 22
            and result["unclassified_p13"] == 0, "p13 coverage mismatch")
    require(digest(sorted((k, t[-1]) for k, t in rows.items())) == result["cover13_sha256"]
            and sum(t[-1] for t in rows.values()) == result["total_roots"]
            == 2541*P**33+231*P**36, "p13 count/digest mismatch")


def verify_p14(result):
    lines = read("sources/969/replay-output.txt").decode().splitlines()
    rows = [literal_eval(line[4:]) for line in lines if line.startswith("C14 ")]
    require(sorted(row[0][1] for row in rows) == list(range(11)), "missing p14 chart")
    live = []
    blocks = total = 0
    for address, _, _, histogram, field_roots, _ in rows:
        chart = address[1]
        expected = (((15, 2, 2, P**13), 110), ((15, 2, 2, P**14), 11))
        require(histogram == (expected if chart == 6 else (((14, 1, 0, 0), 121),)),
                f"wrong p14 histogram s={chart}")
        require(field_roots == sum(kind[-1]*n for kind, n in histogram), "wrong field-root count")
        blocks += sum(n for _, n in histogram)
        total += field_roots * P**25
        if field_roots:
            live.append(chart)
    h = digest(sorted(rows))
    require(live == [result["live_chart"]] == [6] and blocks == result["old_blocks"] == 1331,
            "p14 live chart/old blocks")
    require(h == result["coefficient_ledger_sha256"]
            and total == result["total_roots"] == 231*P**38
            and lines[-1] == f"TOTAL14 11 {total} {h}", "p14 count/digest mismatch")


def verify_receipts(runs, replay):
    require(runs.keys() == ENTRYPOINTS.keys(), "receipt coverage mismatch")
    published = {"968": "sources/968/replay-output.txt", "972-merge": BATCH + "merge_j9_13.out"}
    for key, expected in ENTRYPOINTS.items():
        row = runs[key]
        require(row["argv"] == expected and row["exit_code"] == 0
                and row["wall_seconds"] > 0
                and row["stderr_sha256"] == sha256(b"").hexdigest(), f"invalid run {key}")
        stdout = read(row["stdout_file"])
        require(row["stdout_file"] == f"receipts/{key}.stdout"
                and sha256(stdout).hexdigest() == row["stdout_sha256"], f"stdout digest {key}")
        if key in published:
            require(stdout == read(published[key]), f"wrong publisher readback {key}")
        if replay:
            argv = [sys.executable, *expected[1:]] if expected[0] == "python3" else expected
            run = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=30)
            require(run.returncode == 0 and not run.stderr and run.stdout == stdout,
                    f"replay mismatch {key}: exit={run.returncode}; {run.stderr!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    options = parser.parse_args()
    manifest = load("manifest.json")
    n = verify_sources(load(manifest["source_map"]), manifest)
    verify_p13(manifest["results"]["972"])
    verify_p14(manifest["results"]["969"])
    verify_receipts(load(manifest["light_runs"]), options.replay_light)
    mode = "reproduced" if options.replay_light else "validated"
    print(f"{n} fixed Git blobs verified; seven light receipts {mode}.")
    print("#972: 121 p12 keys = 99 extinct + 22 live; both partition digests and COVER13 recomputed.")
    print("#969: eleven p14 chart summaries recomputed; only s=6 survives for fixed K9(1).")
    print("Dense coefficient replay status comes from the fixed publisher receipts.")


if __name__ == "__main__":
    main()
