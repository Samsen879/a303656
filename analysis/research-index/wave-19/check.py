#!/usr/bin/env python3
"""Wave 19 offline verification. --replay-light requires Node.js."""
import argparse
from ast import literal_eval
from fractions import Fraction
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PYTHON = ["python3", "-I", "-S", "-B"]
COMMANDS = {
    "973": ["node", "sources/973/replay.mjs"],
    "974": PYTHON + ["sources/974/replay.py"],
    "975": ["node", "sources/975/replay.mjs"],
    "976": PYTHON + ["sources/976/replay.py"],
    "977": PYTHON + ["sources/977/verify.py"],
    "978": PYTHON + ["sources/978/depth.py"],
}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(data):
    return sha256(data).hexdigest()


def packed(value):
    return (json.dumps(value, separators=(",", ":")) + "\n").encode()


def verify_sources(manifest, source_map):
    baseline = source_map["baseline"]
    rows = source_map["sources"] + source_map["upstream"]
    require(baseline in rows and baseline["pr"] == manifest["baseline_pr"] == 787
            and baseline["head"] == manifest["baseline_head"], "wrong anchor")
    expected = set(COMMANDS) | {"979"}
    require(set(manifest["results"]) == expected and set(source_map["prs"]) == expected | {"787"},
            "wrong PR coverage")
    require(len({x["file"] for x in rows}) == len(rows), "duplicate source path")
    heads = {}
    for row in rows:
        b = read(row["file"])
        computed = sha1(f"blob {len(b)}\0".encode() + b).hexdigest()
        require(computed == row["blob"], f"Git blob mismatch: {row['file']}")
        heads.setdefault(row["pr"], set()).add(row["head"])
    require(all(len(group) == 1 for group in heads.values()), "inconsistent source pins")
    for pr, row in source_map["prs"].items():
        require(row["number"] == int(pr) and heads[int(pr)] == {row["head"]}, f"wrong head #{pr}")
    for edge in source_map["edges"]:
        require(edge["source"] in heads and str(edge["target"]) in expected,
                f"unpinned proof input: {edge}")
    require(read("sources/977/verify.py") == read("sources/978/verify.py"), "#978 copied input differs")
    return len(rows)


def verify_receipts(runs, replay):
    require(runs.keys() == COMMANDS.keys(), "wrong receipt coverage")
    for pr, argv in COMMANDS.items():
        row = runs[pr]
        require(row["argv"] == argv and row["wall_seconds"] > 0 and row["exit_code"] == 0
                and row["stderr_sha256"] == digest(b""), f"invalid run #{pr}")
        stdout = read(row["stdout_file"])
        require(row["stdout_file"] == f"receipts/{pr}.stdout"
                and digest(stdout) == row["stdout_sha256"], f"bad stdout #{pr}")
        upstream = f"sources/{pr}/replay-output.txt"
        if (ROOT / upstream).is_file():
            require(stdout == read(upstream), f"wrong publisher readback #{pr}")
        if replay:
            cmd = [sys.executable, *argv[1:]] if argv[0] == "python3" else argv
            run = subprocess.run(cmd, cwd=ROOT, capture_output=True, timeout=30)
            require(run.returncode == 0 and not run.stderr and run.stdout == stdout,
                    f"replay mismatch #{pr} exit={run.returncode}; {run.stderr!r}")


def verify_finite_arithmetic(manifest):
    background = 2*(Fraction(1, 57349)-Fraction(1, 69067))*(
        Fraction(1, 55837*48857)+Fraction(1, 50789*49201))
    figures = [Fraction(1, 57349*55837)-background, -Fraction(1, 69067*50789)-background]
    require([str(x) for x in figures] == manifest["results"]["975"]["values"]
            and figures[0] > 0 > figures[1], "#975 signs or background mismatch")

    # The depth replay prints the common step J. Independently recompute the
    # extra global obstruction from the original h1 label modulo 41G.
    depth = next(line for line in read("receipts/978.stdout").decode().splitlines()
                 if line.startswith("DEPTH "))
    step = int(depth.split()[2])
    g = 72*(127*103*131*151)**2
    c, u = 20186395111860173428050, 696150
    k = c-u*(127*103*131*151+1)//2
    mod = 41*g
    difference = (pow(3, c, mod)+pow(5, c, mod)-pow(3, k+u, mod)-pow(5, u, mod)) % mod
    require(difference == 8*g and step % 41 == 37 and (1+113*step) % 41 == 0,
            "#978 t=113 global denominator gate")

    old = load("sources/787/wave-18-manifest.json")["results"]["972"]
    new = manifest["preserved"]["972"]
    require(all(old[k] == new[k] for k in ("active_p12", "extinct_p13", "live_p13",
                                           "cover13_sha256"))
            and old["root_monomial"] == new["total_p13"], "#972 anchor drift")


def original_rows(point, modulus):
    def conv(a, b):
        c = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] += x*y
        return c

    pieces = [(label, *point[8*i:8*i+8]) for i, label in enumerate((1740, 1722, 1688, 1362))]
    squares = [conv(piece, piece) for piece in pieces]
    out = [sum(c*w[j] for c, w in zip((705, -571, -189, 55), squares))
           for j in range(1, 17)]
    for i, constant in enumerate((405, 25, 91125), 1):
        squares[i][0] -= constant

    def mix(weights):
        return [Fraction(sum(c*w[j] for c, w in zip(weights, squares[1:])), -22560)
                for j in range(17)]

    a, b, z = map(mix, ((100, -120, 20), (-728, 648, 80), (-18100, -6480, 2020)))
    f = conv(a, b)
    for j, value in enumerate(z):
        f[j] -= value
    root = [609]
    for j in range(1, 17):
        root.append((f[j]-sum(root[i]*root[j-i] for i in range(1, j)))/1218)
    square = conv(root, root)
    out.extend(f[j]-square[j] for j in range(17, 33))
    out.append(point[0]-1)
    return [Fraction(y).numerator*pow(Fraction(y).denominator, -1, modulus) % modulus for y in out]


def verify_979(result):
    require(result["key"] == "K5(0)" and result["key_tuple"] == [0, 7, 2, 2, 5],
            "wrong p14 key")
    lines = read("sources/979/replay-output.txt").decode().splitlines()
    charts = [literal_eval(s[4:]) for s in lines if s.startswith("C14 ")]
    require(sorted(row[0][1] for row in charts) == list(range(11))
            and len(charts) == result["p14_live_charts"], "incomplete p14 chart summary")
    for _, _, signature, bins, field_count, _ in charts:
        require(signature == (0, 1, 0, 11, 2, 121)
                and bins == ((0, 110), (11**11, 11)) and field_count == 11**12,
                "wrong chart histogram")
    require(sum(sum(mult for _, mult in row[3]) for row in charts) == result["p14_old_blocks"],
            "wrong old-block count")
    total = sum(row[4]*11**23 for row in charts)
    ledger = digest(packed(sorted(charts)))
    footer = next(s.split() for s in lines if s.startswith("TOTAL "))
    require(total == 11**36 == int(footer[3])
            and ledger == result["p14_ledger_sha256"] == footer[4], "wrong p14 total/digest")

    expected = {"False": [(14, 8), (28, 1)], "True": []}
    seen = set()
    for line in lines:
        if line.startswith("RAW90 "):
            kind = line.split()[1]
            h, _, coords = re.search(r" ([a-f0-9]{64}) (\([^()]+\)) (\([^()]+\))$", line).groups()
            point = literal_eval(coords)
            require(len(point) == 32 and digest(packed(point)) == h, "incorrect raw coordinates")
            f = original_rows(point, 11**14)
            require(len(f) == 33 and not any(y % 11**13 for y in f)
                    and [(i, y//11**13) for i, y in enumerate(f) if y] == expected[kind],
                    f"wrong raw carries: {kind}")
            seen.add(kind)
    require(seen == set(expected), "missing raw controls")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    options = parser.parse_args()
    manifest = load("manifest.json")
    count = verify_sources(manifest, load(manifest["source_map"]))
    verify_receipts(load(manifest["light_runs"]), options.replay_light)
    verify_finite_arithmetic(manifest)
    verify_979(manifest["results"]["979"])
    mode = "reproduced" if options.replay_light else "validated"
    print(f"{count} fixed Git blobs verified; six light receipts {mode}.")
    print("#975 exact rational signs and #978 t=113 integer obstruction verified.")
    print("#979 fixed K5(0) selected ancestor: 11 chart summaries and two printed base controls verified.")
    print("#979 full 1,331-block coefficient replay comes from the fixed publisher receipt.")


if __name__ == "__main__":
    main()
