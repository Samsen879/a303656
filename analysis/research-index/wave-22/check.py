#!/usr/bin/env python3
"""Verify frozen Wave 22 evidence and exact q8 ninth-layer coverage."""
import argparse
from ast import literal_eval
from collections import Counter
from itertools import product
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import q8_resume as q8


P = 11
PY = ["python3", "-I", "-S", "-B"]
COMMANDS = {
    "995": ["node", "sources/995/replay.mjs"],
    "996": PY+["sources/996/replay.py"],
    "997": PY+["sources/997/replay.py"],
    "998": PY+["sources/998/raw_k97_p14.py", "sources/998/k97_14.out"],
}
SHA = "575411b5a7a340ffcd7b87e1d1554c3a2a4e0d8c9211a82c6ae4716ff80ad807"


def read(name):
    return (ROOT/name).read_bytes()


def load(name):
    return json.loads(read(name))


def verify_sources():
    index = load("source-map.json")
    seen = {}
    heads = {}
    for row in index["sources"]:
        p = row["file"]
        q8.need(p not in seen and q8.blob(read(p)) == row["blob"], f"blob mismatch: {p}")
        seen[p] = row
        heads.setdefault(row["pr"], set()).add(row["head"])
    base = index["baseline"]
    q8.need(seen[base["file"]] == base and base["pr"] == 787
            and base["head"] == "3964ed516ceeb8c329a64d5ca34571ccbc2a5833", "wrong anchor")
    q8.need(all(len(h) == 1 for h in heads.values())
            and {str(x["pr"]) for x in index["prs"]} == set(COMMANDS) | {"787"}, "wrong heads")
    for row in index["prs"]:
        q8.need(heads[row["pr"]] == {row["head"]}, f"inconsistent head #{row['pr']}")
    for edge in index["edges"]:
        q8.need(edge["source"] in heads and edge["target"] in heads, f"unpinned dependency {edge}")
    return len(seen)


def verify_prs(replay, python_only):
    runs = load("receipts/light-runs.json")
    q8.need(runs.keys() == COMMANDS.keys(), "wrong PR replay coverage")
    for pr, argv in COMMANDS.items():
        row = runs[pr]
        stdout = read(f"receipts/{pr}.stdout")
        q8.need(row["argv"] == argv and row["exit_code"] == 0 and row["wall_seconds"] > 0
                and row["stdout_sha256"] == q8.digest(stdout)
                and row["stderr_sha256"] == q8.digest(b""), f"invalid light receipt {pr}")
        upstream = ROOT/f"sources/{pr}/replay-output.txt"
        if upstream.is_file():
            q8.need(upstream.read_bytes() == stdout, f"publisher stdout differs {pr}")
        if replay or (python_only and argv[0] == "python3"):
            args = [sys.executable, *argv[1:]] if argv[0] == "python3" else argv
            r = subprocess.run(args,cwd=ROOT,capture_output=True,timeout=30)
            q8.need(r.returncode == 0 and r.stdout == stdout and not r.stderr, f"replay failed {pr}")
    last = read("sources/998/k97_14.out").decode().splitlines()[-2:]
    q8.need(last == [f"TOTAL14 11 {231*P**38} "
                      "074caa548b30bbc3dc69bd8935c4e9e5fc2770aceae0d8ed9c9950f401dd0931 PAIRED 121",
                      "ROW15 (2, 9, 4, 2) QUADRATIC-SIGN-PREDICTIONS (10, 6, 7, 6) ACTUAL 0"],
            "#998 publisher ledger")
    predictions = [10*(-8-18*a+80*b)**2 % P for a,b in product((1,-1), repeat=2)]
    coeff = [2*c*d % P for c,d in zip((705,-571,-189,5),(1,10,10,9))]
    q8.need(predictions == [10,6,7,6] and coeff == [2,9,4,2],
            "#998 finite interpolation and mixed-precision arithmetic")
    n = sum(replay or (python_only and argv[0] == "python3") for argv in COMMANDS.values())
    return n


def canonical_parents():
    raw = read("sources/345/parent_ledger.txt")
    ledger = [literal_eval(line[7:]) for line in raw.decode().splitlines()]
    q8.need(q8.blob(raw) == q8.LEDGER_PIN and len(ledger) == 121
            and q8.digest(q8.packed(ledger)) == q8.CANONICAL, "wrong parent anchor")
    parents = {alpha: x for q,alpha,beta,x,depth,_ in ledger if q == 8}
    q8.need(set(parents) == set(range(P)) and len(set(parents.values())) == P, "wrong q8 parents")
    return parents


def verify_record(payload):
    old, new = Counter(), Counter()
    for _, rho, details in payload["record"]:
        old[rho,len(details)] += 1
        for _, _, proof in details:
            live = proof == [1,1]
            q8.need((rho == 0 and live) or (proof[0] == 29 and 0 < proof[1] < P),
                    "unexpected original block proof")
            new[rho,live] += 1
    q8.need(old == {(1,0):44,(1,2):66,(0,10):11}
            and new == {(1,False):132,(0,False):88,(0,True):22}, "phase coverage histogram")


def verify_phase_run(alpha, data):
    prefix = f"receipts/q8-alpha-{alpha:02}"
    out = read(prefix+".stdout")
    if alpha:
        row = load(prefix+".json")
        cmd = PY+["-u","q8_resume.py","--input-root","../../..","phase","--alpha",
                  str(alpha),"--output","q8-checkpoints"]
        q8.need(row["alpha"] == alpha and row["argv"] == cmd and row["exit_code"] == 0
                and 0 < row["wall_seconds"] <= row["timeout_seconds"] == 85
                and q8.digest(out) == row["stdout_sha256"]
                and q8.digest(read(prefix+".stderr")) == row["stderr_sha256"] == q8.digest(b"")
                and q8.digest(data) == row["checkpoint_sha256"], f"invalid run alpha={alpha}")
    else:
        pin = load("sources/787/wave-21-manifest.json")["q8"]["checkpoint_sha256"]
        q8.need(q8.digest(data) == pin, "Wave 21 inherited checkpoint changed")
    return out.decode().splitlines()[0]


def verify_q8(input_root):
    parents = canonical_parents()
    if input_root is not None:
        paths, live_parents = q8.pins(input_root.resolve())
        q8.need(live_parents == parents and len(paths) == 18, "wrong live input set")
        env = q8.prepare(paths, 0, None, None)
        for alpha in range(P):
            q8.expected_parent(env, alpha, parents)
    q8.need({x.name for x in (ROOT/"q8-checkpoints").glob("*.json")} ==
            {f"alpha-{i:02}.json" for i in range(P)}, "not exactly eleven shards")
    reference = read("sources/325/replay_log.txt").decode().splitlines()
    original_rows = [l for l in reference if re.match(r"^\d+ \d+ \d+ Counter\(", l)]
    q8.need(len(original_rows) == P and reference[-1] == f"digest {SHA}", "original #325 receipt")
    ledger, lifted, files = [], set(), []
    for alpha in range(P):
        path = ROOT/f"q8-checkpoints/alpha-{alpha:02}.json"
        payload = q8.load_checked(path)
        q8.validate_phase(payload, alpha, parents[alpha])
        verify_record(payload)
        data = path.read_bytes()
        q8.need(verify_phase_run(alpha, data) == original_rows[alpha],
                f"#325 stdout differs at alpha={alpha}")
        ledger.append((alpha,payload["parent"],payload["record"]))
        addresses = set()
        for plane in payload["planes"]:
            for point in plane:
                q8.need(len(point) == 7 and all(type(t) is int and 0 <= t < P**2 for t in point),
                        "invalid physical plane point")
                addresses.add(tuple(x+P**2*t for x,t in zip(parents[alpha][25:],point)))
        q8.need(len(addresses) == 22*P**2 and lifted.isdisjoint(addresses),
                "duplicate physical lifted addresses")
        lifted.update(addresses)
        files.append({"alpha":alpha,"sha256":q8.digest(data),"origin":"wave-21" if alpha == 0 else "wave-22"})
    h = q8.digest(q8.packed(ledger))
    q8.need(h == SHA and len(lifted) == P*22*P**2, "cross-phase canonical coverage")
    rounds = [load(f"receipts/q8-alpha-{a:02}.json")["wall_seconds"] for a in range(1,P)]
    return {"stage":"q8_ninth","committed":P,"new":P-1,"inherited":1,"parents":P,
            "blocks":P*P**2,"planes":P*22,"distinct_free_addresses_mod_11_4":len(lifted),
            "roots_mod_11_9":P*2*P**32,"canonical_digest":h,
            "new_phase_wall_sum_seconds":round(sum(rounds),6),
            "slowest_new_phase_seconds":max(rounds),"files":files,
            "q8_tenth":"not run in wave 22","full_plane_generator":"not run in wave 22"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--replay-light",action="store_true")
    mode.add_argument("--replay-python",action="store_true")
    p.add_argument("--input-root",type=Path)
    p.add_argument("--write-coverage",action="store_true")
    args = p.parse_args()
    n = verify_sources()
    nrun = verify_prs(args.replay_light,args.replay_python)
    report = verify_q8(args.input_root)
    f = ROOT/"coverage.json"
    if args.write_coverage:
        f.write_text(json.dumps(report,indent=2)+"\n")
    q8.need(report == load("coverage.json"), "coverage manifest mismatch")
    print(f"{n} pins verified; four PR receipts verified, {nrun} replayed.")
    print(f"q8_ninth: {report['committed']} phases, {report['blocks']} blocks, "
          f"{report['planes']} planes, {report['distinct_free_addresses_mod_11_4']} distinct addresses.")
    print(f"Canonical #325 digest {report['canonical_digest']} matched.")


if __name__ == "__main__":
    main()
