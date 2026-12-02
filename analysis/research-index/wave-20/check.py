#!/usr/bin/env python3
"""Verify Wave 20 offline. --replay-light also requires Node.js."""
import argparse
from ast import literal_eval
from hashlib import sha1, sha256
from itertools import product
import json
from math import gcd
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PYTHON = ["python3", "-I", "-S", "-B"]
COMMANDS = {"980": ["node", "sources/980/replay.mjs"],
            "986": PYTHON + ["sources/986/raw_k9pair14.py", "sources/986/k9_pair14.out"]}
COMMANDS.update({str(n): PYTHON + [f"sources/{n}/replay.py"] for n in range(981, 985)})


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(data):
    return sha256(data).hexdigest()


def verify_sources(manifest, source_map):
    entries = source_map["sources"] + source_map["upstream"]
    base = source_map["baseline"]
    expected = set(COMMANDS)
    require(base in entries and base["pr"] == manifest["baseline_pr"] == 787
            and base["head"] == manifest["baseline_head"], "wrong anchor")
    require(set(manifest["results"]) == expected and set(source_map["prs"]) == expected | {"787"},
            "wrong PR coverage")
    require(len({row["file"] for row in entries}) == len(entries), "duplicate file")
    heads = {}
    for row in entries:
        data = read(row["file"])
        oid = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        require(oid == row["blob"], f"wrong blob: {row['file']}")
        heads.setdefault(row["pr"], set()).add(row["head"])
    require(all(len(h) == 1 for h in heads.values()), "inconsistent heads")
    for pr, row in source_map["prs"].items():
        require(row["number"] == int(pr) and heads[int(pr)] == {row["head"]}, f"wrong head #{pr}")
    for edge in source_map["edges"]:
        require(edge["source"] in heads and edge["target"] in heads, f"unpinned edge {edge}")
    return len(entries)


def verify_receipts(runs, replay):
    require(runs.keys() == COMMANDS.keys(), "wrong receipt set")
    for pr, expected in sorted(COMMANDS.items()):
        row = runs[pr]
        require(row["argv"] == expected and row["wall_seconds"] > 0 and row["exit_code"] == 0
                and row["stderr_sha256"] == digest(b""), f"invalid run #{pr}")
        name = f"receipts/{pr}.stdout"
        stdout = read(name)
        require(row["stdout_file"] == name and digest(stdout) == row["stdout_sha256"],
                f"stdout digest #{pr}")
        upstream = ROOT / f"sources/{pr}/replay-output.txt"
        if upstream.is_file():
            require(stdout == upstream.read_bytes(), f"publisher readback #{pr}")
        if replay:
            argv = [sys.executable, *expected[1:]] if expected[0] == "python3" else expected
            run = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=30)
            require(run.returncode == 0 and not run.stderr and run.stdout == stdout,
                    f"replay mismatch #{pr} exit={run.returncode}: {run.stderr!r}")


def verify_priority(manifest, source_map):
    priority = manifest["priority_followup"]
    p345 = priority["345"]
    data = read(p345["timing_receipt"])
    require(digest(data) == p345["timing_receipt_sha256"], "historical receipt mismatch")
    timing = [json.loads(line) for line in data.splitlines()]
    require(sum(row["event"] == "pass" for row in timing) == p345["completed_stages"] == 7
            and timing[-2]["stage"] == "q4_tenth.py" and timing[-2]["event"] == "pass"
            and timing[-1] == {"stage": p345["first_incomplete_stage"], "event": "start"},
            "wrong historical checkpoint state")
    lines = read("sources/345/parent_ledger.txt").decode().splitlines()
    ledger = [literal_eval(line[7:]) for line in lines]
    require(all(line.startswith("parent ") for line in lines) and
            {(r[0], r[1]) for r in ledger} == set(product(range(11), repeat=2)) and
            len(ledger) == len({r[3] for r in ledger}) == p345["canonical_parent_rows"] == 121,
            "bad fixed plane ledger coverage")
    packed = (json.dumps(ledger, separators=(",", ":")) + "\n").encode()
    h = digest(packed)
    require(h == p345["canonical_ledger_sha256"] and h in read("sources/693/audit.py").decode(),
            "fixed ledger differs from #693 input assertion")
    for name in ("q8_ninth.py", "q8_tenth.py"):
        source = read(f"sources/328/{name}").decode()
        require("for alpha in range(p):" in source and "ledger.append((alpha,X,record))" in source,
                f"checkpoint seam missing: {name}")

    p367 = priority["367"]
    roles = {e["source"]: e["role"] for e in source_map["edges"] if e["target"] == 367}
    require(set(roles) == set(p367["variance_inputs"] + [p367["selector_compression_input"]]
                             + p367["integer_transfer_inputs"]), "incomplete #367 proof graph")
    log = read("sources/367/root.log").decode()
    row = re.search(r"^2 (\d+) (\d+) (\[[^\]]+\])$", log, re.M)
    require(row is not None and [int(row[1]), int(row[2])] == p367["upper_numerators"]
            and literal_eval(row[3]) == p367["worst_slices"] and p367["denominator"] == 10**18,
            "inconsistent #367 directed-rounding readback")
    frozen = manifest["preserved"]["972"]
    log = read("sources/972/merge_j9_13.out").decode()
    require(log == f"j9 keys: {frozen['active_p12']} active at p12; {frozen['extinct_p13']} extinct, "
            f"{frozen['live_p13']} live at p13\nTOTAL13 {2541*11**33+231*11**36}\n"
            f"COVER13 {frozen['cover13_sha256']}\n", "wrong #972 inheritance")


def verify_examples(manifest):
    r = manifest["results"]
    first, second, total, scale = map(int, read("receipts/980.stdout").decode().splitlines()[1].split())
    require(first+second == total and second == -4*scale, "#980 finite CRT energy mismatch")
    small = r["981"]["true_smaller_control"]
    require(small["g"] == gcd(small["m"], 16**2+24**2) == 13
            and small["ell"] == small["m"]//small["g"] == 3
            and 204 % small["m"] != 0 and 51 % small["ell"] == 0, "#981 split-control mismatch")
    d = r["983"]["mod23"]
    b = d["ratio"]
    p = 23
    require(b == (2*d["D2"]*pow(d["D1"], -1, p)) % p
            and (b*b-2*b) % p == d["norm_coefficient"] != 0, "#983 mod-23 veto mismatch")


def verify_k9(result):
    require(result["key_tuple"] == [0, 5, 4, 0, 9]
            and result["other_key_tuple"] == [1, 4, 0, 8, 9], "wrong K9 keys")
    p = 11
    for u, v, w in product(range(p), repeat=3):
        x, y, z = (4+9*u+5*v)%p, (9+9*u+2*v+10*w)%p, (10+5*u+3*w)%p
        require((9*v+4*w-6*(1+x+y+3*z))%p == 0 and
                (u+6*v+3*w-x-6*y-3*z)%p == 0, "label transport is not preserved")
    require((9*(2*3)-5*(9*3-10*5)) % p == 4, "wrong pairing determinant")
    lines = read("sources/986/k9_pair14.out").decode().splitlines()
    match = [literal_eval(re.match(r"MATCH [01] (\([^()]+\)) ", line)[1])[:3]
             for line in lines if line.startswith("MATCH ")]
    require(match == [(0, 0, 10), (4, 10, 7)], "wrong published matched control")
    count = (110*p**13+11*p**14)*p**25
    require(count == 231*p**38, "wrong p14 formula")
    footer = [f"TOTAL14 {k} 11 {count} {h}" for k, h in enumerate(result["p14_digests"])]
    require(lines[-3:] == footer + [f"PAIRED {result['paired_blocks']}"]
            and result["paired_blocks"] == 121, "wrong publisher p14 readback")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    options = parser.parse_args()
    manifest = load("manifest.json")
    source_map = load(manifest["source_map"])
    n = verify_sources(manifest, source_map)
    verify_receipts(load(manifest["light_runs"]), options.replay_light)
    verify_priority(manifest, source_map)
    verify_examples(manifest)
    verify_k9(manifest["results"]["986"])
    mode = "reproduced" if options.replay_light else "validated"
    print(f"{n} fixed Git blobs verified; six finite receipts {mode}.")
    print("#345 fixed ledger and first incomplete generation stage verified; no generator rerun.")
    print("#367 proof inputs and directed-rounding upper bounds verified from frozen sources.")
    print("#986 K9(0) pairing algebra checked; dense 121-block matching remains publisher replay.")


if __name__ == "__main__":
    main()
