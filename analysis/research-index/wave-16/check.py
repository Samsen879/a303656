#!/usr/bin/env python3
"""Verify the frozen wave-16 bundle offline. --replay-light needs Node.js."""
import argparse
import ast
import json
import re
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRS = {str(n) for n in range(952, 962)}
PYTHON = [sys.executable, "-I", "-S", "-B"]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(name):
    return (ROOT / name).read_bytes()


def load(name):
    return json.loads(read(name))


def digest(data):
    return sha256(data).hexdigest()


def validate_sources(manifest, source_map):
    baseline = source_map["baseline"]
    require(baseline["pr"] == manifest["baseline_pr"] == 787
            and baseline["head"] == manifest["baseline_head"], "baseline mismatch")
    require(set(source_map["prs"]) == PRS | {"787"}, "PR coverage mismatch")
    require(set(manifest["results"]) == PRS, "result coverage mismatch")
    entries = source_map["sources"] + source_map["upstream"]
    require(len({entry["file"] for entry in entries}) == len(entries), "duplicate file")
    require(baseline in entries, "baseline source missing")
    by_pr = {}
    for item in entries:
        pr = str(item["pr"])
        by_pr.setdefault(pr, set()).add(item["head"])
        require(len(by_pr[pr]) == 1, f"multiple heads for #{pr}")
        data = read(item["file"])
        blob = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        require(blob == item["blob"], f"Git blob mismatch: {item['file']}")
    for pr, item in source_map["prs"].items():
        require(by_pr[pr] == {item["head_sha"]}, f"PR head mismatch: #{pr}")
    for edge in source_map["edges"]:
        require(str(edge["source"]) in by_pr and str(edge["target"]) in PRS,
                f"unpinned edge: {edge}")
    return len(entries)


def thin_keys(families):
    return {
        (i, (c-i) % 11, (3+3*c-4*i) % 11, (5-2*c-3*i) % 11, 5)
        for c in families for i in range(11)
    }


def check_keys(result):
    data = read("sources/953/thin88_keys13.out")
    note = read("sources/953/README.md").decode()
    require(digest(data) == result["published_stdout_sha256"], "#953 stdout hash")
    for field in ("published_stdout_sha256", "published_all_gate_sha256",
                  "published_row_ledger_sha256"):
        require(result[field] in note, f"#953 published digest missing: {field}")
    rows = data.decode().splitlines()
    pattern = r"ROW29 (\([^()]+\)) (\d+) (\d+) 3 ([0-9a-f]{64})"
    family_digits = {int(k): v for k, v in result["row29_by_family"].items()}
    keys = set()
    seen_digits = Counter()
    for row in rows:
        if row.startswith("ROW29 "):
            match = re.fullmatch(pattern, row)
            require(match is not None, f"#953 malformed row: {row}")
            raw_key, family, digit, _ = match.groups()
            key = ast.literal_eval(raw_key)
            c, digit = int(family), int(digit)
            require(key not in keys and (key[0]+key[1]) % 11 == c
                    and digit == family_digits[c], f"#953 incompatible row: {key}")
            keys.add(key)
            seen_digits[c, digit] += 1
    require(keys == thin_keys(family_digits) and len(keys) == result["new_extinct_keys"],
            "#953 thin-key coverage mismatch")
    require(seen_digits == Counter({(c, d): 11 for c, d in family_digits.items()}),
            "#953 row-29 family counts")
    require(rows[-1] == f"LEDGER {len(keys)} {result['published_row_ledger_sha256']}",
            "#953 row ledger digest readback")
    raw = [ast.literal_eval(re.match(r"RAW29 (\([^()]+\)) ", row)[1])
           for row in rows if row.startswith("RAW29 ")]
    require(len(raw) == result["local_raw_controls"] == 8 and set(raw) <= keys
            and {(key[0]+key[1]) % 11 for key in raw} == set(family_digits),
            "#953 raw control coverage")
    prior = set()
    prior_rows = read("sources/947/new_keys13_thin.out").decode().splitlines()
    for row in prior_rows:
        if row.startswith("TOTAL "):
            match = re.fullmatch(
                r"TOTAL (\([^()]+\)) \([^()]+\) 1 0 (\d+) 0 [0-9a-f]{64}", row)
            require(match is not None and int(match[2]) == 11**30, f"#947 thin row: {row}")
            prior.add(ast.literal_eval(match[1]))
    require(prior == thin_keys({0}) and len(prior) == result["previous_947_extinct_keys"],
            "#947 thin-key coverage mismatch")
    active = {
        (i, j, (3*j-i+2*e+4) % 11, (7-5*i-2*j+4*e) % 11, e)
        for i in range(11) for j in range(11) for e in (5, 9)
        if (e == 5 and (i+j) % 11 != 4) or (e == 9 and (i+j) % 11 == 5)
    }
    live = {(8, 10, 3, 0, 5), (0, 5, 4, 0, 9)}
    extinct = keys | prior
    require(not keys & prior and not extinct & live and (extinct | live) <= active,
            "key sets overlap or leave original gauge")
    counts = len(active), len(extinct), len(live), len(active - extinct - live)
    require(counts == tuple(result[k] for k in (
        "p12_active_keys", "combined_extinct_keys", "known_p13_live_keys",
        "unclassified_p13_active_keys")), "coverage totals mismatch")
    return counts


def pell_power(base, exponent):
    def multiply(left, right):
        a, b = left
        c, d = right
        return (a*c + 250*b*d) % 81, (a*d + b*c) % 81

    point = (1, 0)
    base = tuple(x % 81 for x in base)
    while exponent:
        if exponent & 1:
            point = multiply(point, base)
        base = multiply(base, base)
        exponent //= 2
    return point


def check_negative_gate(expected):
    require(expected == {"expression": "2t-27", "modulus": 81, "residue": 54,
                         "valuation_3": 3}, "unexpected -27 gate specification")
    for pr in (954, 957):
        tree = ast.parse(read(f"sources/{pr}/verify.py"))
        constants = {node.targets[0].id: ast.literal_eval(node.value)
                     for node in tree.body if isinstance(node, ast.Assign)
                     and isinstance(node.targets[0], ast.Name)
                     and node.targets[0].id in {"R", "M", "beta"}}
        unit = constants["beta"]
        require(pell_power(unit, 2 * constants["M"]) == (1, 0), f"#{pr} gate period")
        a, z = pell_power(unit, 2 * constants["R"])
        residue = (2*(500*z**4 + 180*z*z) - 27) % 81
        require((a, z, residue) == (1, 54, 54) and residue % 27 == 0 and residue != 0,
                f"#{pr} incorrect v3 at -27")


def check_receipts(receipts, replay):
    require(set(receipts) == PRS, "receipt coverage mismatch")
    for pr, receipt in sorted(receipts.items()):
        if int(pr) in (952, 956, 958, 961):
            expected = ["node", f"sources/{pr}/verify.js"]
            argv = expected
        else:
            args = [f"sources/{pr}/verify.py"]
            if pr == "953":
                args = ["sources/953/raw_thin88_verify.py", "sources/953/thin88_keys13.out"]
            argv = PYTHON + args
            expected = ["python3"] + argv[1:]
        require(receipt["argv"] == expected and receipt["wall_seconds"] > 0
                and receipt["exit_code"] == 0 and receipt["stderr_sha256"] == digest(b""),
                f"invalid light receipt for #{pr}")
        stdout = read(f"receipts/{pr}.stdout")
        require(digest(stdout) == receipt["stdout_sha256"], f"stdout hash mismatch: #{pr}")
        if replay:
            run = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=30)
            require(run.returncode == 0 and run.stdout == stdout and not run.stderr,
                    f"light replay disagrees: #{pr}, exit {run.returncode}, {run.stderr!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    options = parser.parse_args()
    manifest = load("manifest.json")
    n = validate_sources(manifest, load(manifest["source_map"]))
    active, extinct, live, pending = check_keys(manifest["results"]["953"])
    check_negative_gate(manifest["protected_minus27"])
    formal_fraction = 1 - Fraction(103 * 131 * 151, 8 * 104 * 132 * 152)
    require(str(formal_fraction) == manifest["results"]["959"]["formal_filter_fraction"],
            "#959 formal filter mismatch")
    check_receipts(load(manifest["light_runs"]), options.replay_light)
    mode = "Ten light controls reproduced" if options.replay_light else "Ten light receipts checked"
    print(f"{n} fixed Git blobs verified. {mode}.")
    print(f"Fixed gauge: {active} active p12 keys, {extinct} extinct at p13, "
          f"{live} live at p13, {pending} unclassified.")
    print("Protected -27: residue 54 modulo 81 gives v3=3 for both progressions.")
    print("#953 dense replay: publisher receipt readback.")


if __name__ == "__main__":
    main()
