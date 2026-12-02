#!/usr/bin/env python3
"""Check Wave 21 offline. --replay-light restarts finite PR controls (Python and Node)."""
import argparse
from ast import literal_eval
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import q8_resume as q8
PYTHON = ["python3", "-I", "-S", "-B"]
COMMANDS = {str(n): ["node", f"sources/{n}/replay.mjs"] for n in (985, 989, 992)}
COMMANDS.update({str(n): PYTHON+[f"sources/{n}/replay.py"] for n in (987, 988, 990, 991, 994)})
COMMANDS["993"] = PYTHON+["sources/993/raw_k92_p14.py", "sources/993/k92_14.out"]


def read(path):
    return (ROOT / path).read_bytes()


def load(path):
    return json.loads(read(path))


def verify_pins(m, index):
    rows = index["sources"]+index["upstream"]
    baseline = index["baseline"]
    q8.need(baseline in rows and baseline["pr"] == 787 and baseline["head"] == m["baseline_head"],
            "wrong pinned anchor")
    q8.need(set(m["results"]) == set(COMMANDS)
            and set(index["prs"]) == set(COMMANDS) | {"787"}, "incorrect PR coverage")
    q8.need(len({row["file"] for row in rows}) == len(rows), "duplicated pinned path")
    heads = {}
    for row in rows:
        q8.need(q8.blob(read(row["file"])) == row["blob"], f"wrong file blob: {row['file']}")
        heads.setdefault(row["pr"], set()).add(row["head"])
    q8.need(all(len(x) == 1 for x in heads.values()), "inconsistent pinned heads")
    for pr, row in index["prs"].items():
        q8.need(row["pr"] == int(pr) and heads[int(pr)] == {row["head"]}, f"wrong head #{pr}")
    for edge in index["edges"]:
        q8.need(edge["source"] in heads and edge["target"] in heads, f"unpinned edge: {edge}")
    return len(rows)


def verify_receipts(replay, python_only):
    rows = load("receipts/light-runs.json")
    q8.need(rows.keys() == COMMANDS.keys(), "missing tracked replay")
    for pr, expected in sorted(COMMANDS.items()):
        row = rows[pr]
        stdout = read(f"receipts/{pr}.stdout")
        q8.need(row["argv"] == expected and row["stdout_file"] == f"receipts/{pr}.stdout"
                and row["exit_code"] == 0 and row["wall_seconds"] > 0
                and row["stdout_sha256"] == sha256(stdout).hexdigest()
                and row["stderr_sha256"] == sha256(b"").hexdigest(), f"bad receipt #{pr}")
        pub = ROOT / f"sources/{pr}/replay-output.txt"
        if pub.is_file():
            q8.need(pub.read_bytes() == stdout, f"publisher stdout mismatch #{pr}")
        if replay or (python_only and expected[0] == "python3"):
            argv = [sys.executable, *expected[1:]] if expected[0] == "python3" else expected
            run = subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=30)
            q8.need(run.returncode == 0 and not run.stderr and run.stdout == stdout,
                    f"replay differs #{pr} exit={run.returncode}: {run.stderr!r}")


def verify_q8(m, root):
    frozen = read("sources/345/parent_ledger.txt")
    rows = [literal_eval(s[7:]) for s in frozen.decode().splitlines()]
    q8.need(q8.blob(frozen) == q8.LEDGER_PIN == m["parent_anchor_git_blob"]
            and len(rows) == 121 and q8.digest(q8.packed(rows)) == q8.CANONICAL,
            "wrong inherited parent ledger")
    parents = {v[1]: v[3] for v in rows if v[0] == 8}
    probe = q8.load_checked(ROOT/m["probe"])
    q8.need(probe["inputs"] == q8.stamp() and probe["q"] == 8 and probe["alpha"] == 0
            and tuple(probe["parent"]) == parents[0] and probe["jacobian_rank"] == 25
            and probe["residual"] == [0]*33, "invalid parent control")
    f = ROOT/m["checkpoint"]
    q8.validate_phase(q8.load_checked(f), 0, parents[0])
    proc = load(m["phase_receipt"])
    interrupt = load("receipts/q8-interrupt-alpha01.json")
    q8.need(interrupt["exit_code"] == 124 and interrupt["committed"] is False
            and interrupt["argv"][interrupt["argv"].index("--alpha")+1] == "1",
            "unexpected interruption receipt")
    q8.need(m["committed"] == [0] and m["pending"] == list(range(1,11))
            and proc["exit_code"] == 0 and 0 < proc["wall_seconds"] <= proc["timeout_seconds"]
            and q8.digest(f.read_bytes()) == m["checkpoint_sha256"]
            and m["checkpoint_sha256"] in read("receipts/q8-phase-alpha00.stdout").decode()
            and not read("receipts/q8-phase-alpha00.stderr")
            and read("receipts/q8-resume.stdout") == b"reused alpha=0 verified committed checkpoint\n"
            and read("receipts/q8-missing.stderr").startswith(b"preflight: missing "),
            "unexpected checkpoint/restart receipts")
    if root is not None:
        paths, actual = q8.pins(root.resolve())
        q8.need(len(paths) == m["inputs"] == 18 and parents == actual, "workspace input mismatch")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode_options = parser.add_mutually_exclusive_group()
    mode_options.add_argument("--replay-light", action="store_true")
    mode_options.add_argument("--replay-python", action="store_true")
    parser.add_argument("--input-root", type=Path, help="add an original q8 input preflight")
    args = parser.parse_args()
    m = load("manifest.json")
    n = verify_pins(m, load("source-map.json"))
    verify_receipts(args.replay_light, args.replay_python)
    verify_q8(m["q8"], args.input_root)
    f = read("sources/993/k92_14.out").decode().splitlines()[-1]
    q8.need(f == f"TOTAL14 11 {231*11**38} {m['results']['993']['p14_digest']} PAIRED 121",
            "K9(2) publisher totals")
    log = read("sources/367/root.log")
    q8.need(b"2 224885250841757 227577731963248 [23, 131]" in log, "old #367 bound changed")
    q8.need(m["preserved"]["972"]["cover13_sha256"] in read("sources/972/merge_j9_13.out").decode(),
            "old #972 coverage changed")
    reproduced = len(COMMANDS) if args.replay_light else sum(
        argv[0] == "python3" for argv in COMMANDS.values()) if args.replay_python else 0
    print(f"{n} fixed Git blobs verified; {len(COMMANDS)} finite receipts validated, "
          f"{reproduced} reproduced.")
    print("#345 q8_ninth alpha=0 checkpoint validated; other alphas and full regeneration pending.")


if __name__ == "__main__":
    main()
