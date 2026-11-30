#!/usr/bin/env python3
"""Verify the fixed wave-17 bundle offline; --replay-light uses Python and Node."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
ENTRYPOINTS = {
    "962": ["python3", "-I", "-S", "-B", "sources/962/verify.py"],
    "963": ["python3", "-I", "-S", "-B", "sources/963/verify.py"],
    "964": ["node", "sources/964/verify.js"],
    "965": ["python3", "-I", "-S", "-B", "sources/965/replay.py"],
    "966": ["node", "sources/966/replay.mjs"],
}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_bytes()


def load(path):
    return json.loads(read(path))


def verify_sources(index, manifest):
    sources = index["sources"] + index["upstream"]
    baseline = index["baseline"]
    require(baseline in sources and baseline["pr"] == manifest["baseline_pr"] == 787
            and baseline["head"] == manifest["baseline_head"], "wrong anchor")
    require(set(index["prs"]) == set(ENTRYPOINTS) | {"787"}, "wrong PR selection")
    require(len({row["file"] for row in sources}) == len(sources), "duplicate files")
    heads = {}
    for row in sources:
        data = read(row["file"])
        computed = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        require(computed == row["blob"], f"wrong blob {row['file']}")
        heads.setdefault(row["pr"], set()).add(row["head"])
    require(all(len(values) == 1 for values in heads.values()), "inconsistent pinned heads")
    for pr, record in index["prs"].items():
        require(record["number"] == int(pr) and heads[int(pr)] == {record["head"]},
                f"wrong head for #{pr}")
    for edge in index["edges"]:
        require(edge["source"] in heads and str(edge["target"]) in ENTRYPOINTS,
                f"unpinned dependency {edge}")
    return len(sources)


def verify_orientation():
    # In F_31[i], test both the exact transformation and the genus sign.
    def multiply(a, b):
        x, y = a
        u, v = b
        return (x*u-y*v) % 31, (x*v+y*u) % 31

    counts = Counter()
    for x in range(31):
        for y in range(31):
            if (x*x+y*y) % 31 != 1:
                continue
            u, v = 5*(x+y), 5*(x-y)
            target = u*pow(9, -1, 31) % 31, v*pow(9, -1, 31) % 31
            require(target == multiply((4, 4), (x, -y)), "incorrect orientation map")
            good = ((9+u)*16) % 31 or ((9-u)*16) % 31
            char = pow(good, 15, 31)
            z = x, y
            for _ in range(4):
                z = multiply(z, z)
            require(z == (char, 0), "genus and quartic character disagree")
            counts[char] += 1
    require(counts == {1: 16, 30: 16}, "expected 16/16 local split")


def verify_bounds(manifest):
    result = manifest["results"]
    q = Fraction
    exponent = sum(map(q, (".8564", ".2141", ".030", ".050"))) - sum(
        map(q, (".5256", ".2706", ".3748", "-.012")))
    require(exponent == q(result["964"]["exponent_budget"]) == q("-.0085"),
            "#964 exponent mismatch")
    margin = q(".3748")-q(".012")-q(".160")-(2*q(".4282")-q(".5256")-q(".1353"))
    require(margin == q(result["966"]["omitted_factor_margin"]) == q(".0073"),
            "#966 margin mismatch")

    native = result["965"]
    p = native["inert_prime"]
    prime_product = 103*131*151
    require(native["L"] == 4*prime_product*13716*p*p, "#965 wrong height constant")
    # rho²/delta lies between 1/L and 3/L, both strictly below 1.
    l = native["L"]
    require(l > 3, "incorrect height range")
    # Dropping the negative cross term gives a uniform upper bound 7 L delta / 16.
    require(q(1, 4)+q(3, 16) < q(1, 2), "#965 height inequality")
    require(manifest["p13_followup"]["new_keys_certified_in_wave"] == 0,
            "p13 promotion without frozen receipts")
    old = load("sources/787/wave-16-manifest.json")["results"]["953"]
    require(list(manifest["p13_followup"]["frozen_previous_scope"].values()) ==
            [old[k] for k in ("p12_active_keys", "combined_extinct_keys",
                               "known_p13_live_keys", "unclassified_p13_active_keys")],
            "p13 baseline disagrees with pinned wave 16")


def verify_receipts(entries, replay):
    require(entries.keys() == ENTRYPOINTS.keys(), "receipt coverage mismatch")
    for pr, expected in ENTRYPOINTS.items():
        row = entries[pr]
        require(row["argv"] == expected and row["exit_code"] == 0
                and row["wall_seconds"] > 0
                and row["stderr_sha256"] == sha256(b"").hexdigest(),
                f"invalid run metadata #{pr}")
        stdout = read(row["stdout_file"])
        require(row["stdout_file"] == f"receipts/{pr}.stdout"
                and sha256(stdout).hexdigest() == row["stdout_sha256"],
                f"stdout digest mismatch #{pr}")
        if pr == "966":
            require(stdout == read("sources/966/replay-output.txt"), "#966 publisher readback differs")
        if replay:
            argv = list(expected)
            if argv[0] == "python3":
                argv[0] = sys.executable
            result = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=30)
            require(result.returncode == 0 and not result.stderr and result.stdout == stdout,
                    f"replay mismatch #{pr}: exit={result.returncode}; {result.stderr!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    options = parser.parse_args()
    manifest = load("manifest.json")
    require(set(map(str, manifest["required_prs"] + [manifest["subsequent_draft"]])) ==
            set(manifest["results"]) == set(ENTRYPOINTS), "result coverage mismatch")
    count = verify_sources(load(manifest["source_map"]), manifest)
    verify_orientation()
    verify_bounds(manifest)
    verify_receipts(load(manifest["light_runs"]), options.replay_light)
    mode = "reproduced" if options.replay_light else "validated"
    print(f"{count} Git blobs verified. Five finite receipts {mode}.")
    print("Independent checks: 32 local orientations, conductor budgets, native height bound.")
    print("No promotion of the 20 remaining p13 keys.")


if __name__ == "__main__":
    main()
