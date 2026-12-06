#!/usr/bin/env python3
"""Reclassify exactly three audited records, then replay both G1 gates."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent
ORIGINAL_LEDGER = "af44fecc5b102b94218d11a7be6ccf0857761afe286fc369fc6afc0b284aea3b"
ORIGINAL_REPORT = "bec19da719533ce45d405698c7fb2b53c9e6925127bad1f1b42d0535e0467820"
INPUTS = {
    "strict_amended.py": "05201bf397ccaadd79007bfe450123532fb2f05b8feb99b67e86a438107c238a",
    "blocking_edges.json": "9382f2eea9fd5d4b4e2543cfcbec641b4e402d2611da40fa1c06cd3ab4d45935",
    "exceptions.json": "98d8362f0041c5559dbcfebcebbf8de27455a005c7e76a24056fd7e4bc6fe736",
}
EXACT_CHANGES = {
    (1819, 1803): "METHOD_PROVENANCE",
    (2773, 2765): "PROOF_PROVENANCE",
    (3661, 3656): "COMPARISON",
}

RATIONALE = {
    (1819, 1803): "The corrected short-interval moment method is historical; the numerical bound on filtered multiplicities is not used. The full r2 inert-tail majorant is #1810, and the unweighted marked bound is #1814.",
    (2773, 2765): "Locally re-proves the complete-sum estimate, then changes the parity and singular-prime charts. The odd-half-gap theorem is not an input.",
    (3661, 3656): "Comparative previous upper-barrier context only; the geometry and Fourier degree come from retained #3653.",
}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def derive(data, changes):
    require(changes == EXACT_CHANGES, "unexpected change set")
    require(sha(data) == ORIGINAL_LEDGER, "wrong original ledger bytes")
    rows = {}
    out = []
    edited = set()
    for line in data.splitlines(keepends=True):
        row = json.loads(line)
        parent = row["pr"]
        require(parent not in rows, "duplicate ledger PR")
        rows[parent] = row
        wanted = [t for p, t in changes if p == parent]
        if wanted:
            old = row["depends_on_prs"]
            require(all(old.count(t) == 1 for t in wanted), "unexpected prior dependency list")
            deps = [t for t in old if t not in wanted]
            key = re.compile(rb'("depends_on_prs"\s*:\s*)\[[^\]]*\]')
            matches = list(key.finditer(line))
            require(len(matches) == 1, "ambiguous dependency encoding")
            old_span = matches[0]
            require(json.loads(line[old_span.end(1):old_span.end()]) == old, "unexpected dependency encoding")
            new = line[:old_span.end(1)] + json.dumps(deps).encode() + line[old_span.end():]
            require(json.loads(new) == (row | {"depends_on_prs": deps}), "unexpected row change")
            line = new
            edited.update((parent, target) for target in wanted)
        out.append(line)
    require(edited == set(changes), "missing exact change")
    return b"".join(out), rows

def load_prior():
    for name, oid in INPUTS.items():
        require(sha((ARCHIVE / name).read_bytes()) == oid, f"frozen {name} changed")
    spec = importlib.util.spec_from_file_location("strict_amended", ARCHIVE / "strict_amended.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def run(args):
    prior = load_prior()
    output = args.out.resolve()
    require(not output.exists(), "choose a new output directory")
    output.mkdir(parents=True)
    source = args.ledger.read_bytes()
    revised, rows = derive(source, EXACT_CHANGES)
    env = os.environ | {"GIT_NO_LAZY_FETCH":"1", "GIT_NO_REPLACE_OBJECTS":"1"}
    def git_source(ref, path):
        return subprocess.check_output(["git", "-C",str(args.repo), "show", f"{ref}:{path}"], env=env)

    history = prior.read(ARCHIVE / "blocking_edges.json")
    require({(r["parent"], r["target"]) for r in history} == set(EXACT_CHANGES), "changed edge receipts")
    archive = []
    for r in history:
        parent, target = r["parent"], r["target"]
        for k in ("parent", "target"):
            prior.verify_quote(r[k+"_source"], rows[r[k]]["head_sha"], git_source)
        archive.append(r | {"reclassified_as": EXACT_CHANGES[parent,target],
                            "scope_after_review": RATIONALE[parent,target]})
    (output/"historical_links.json").write_text(json.dumps(archive, indent=2, ensure_ascii=False)+"\n")
    manifest = prior.read(ARCHIVE / "exceptions.json")
    verify = args.seed_dir / "tools/validate_ledger.py"
    seed = args.seed_dir / "seed/ledger_seed.jsonl.xz"
    digests = args.seed_dir / "seed/digests.jsonl.xz"
    tax = args.seed_dir / "schema/route_taxonomy.json"
    def check_inputs():
        for name,oid in prior.FROZEN.items():
            require(sha((args.seed_dir/name).read_bytes()) == oid, f"changed frozen input {name}")
    def baseline(data, report):
        with tempfile.TemporaryDirectory() as d:
            pinned = Path(d)/"ledger.jsonl"
            pinned.write_bytes(data)
            q = subprocess.run([sys.executable, "-I", "-B", str(verify), "--seed", str(seed),
                "--digests", str(digests), "--taxonomy", str(tax), "--full", "--strict",
                "--repo", str(args.repo), "--json", str(report), str(pinned)], env=env,
                capture_output=True, text=True)
            require(report.is_file(), f"missing validator report ({q.returncode}): {q.stderr[-500:]}")
            return q.returncode, prior.read(report)
    check_inputs()
    o = output/"frozen_receipt.json"
    status, initial = baseline(source, o)
    require(status == 1 and sha(o.read_bytes()) == ORIGINAL_REPORT, "original strict receipt not reproduced")
    raw = output/"derived_strict_receipt.json"
    strict_status, check = baseline(revised, raw)
    check_inputs()
    require(sha(args.ledger.read_bytes()) == ORIGINAL_LEDGER, "original ledger modified")
    edited = {f"spine #{p} depends on SUPPORTING #{t} (promote or justify in notes)" for p,t in EXACT_CHANGES}
    require(check["warnings"] == [w for w in initial["warnings"] if w not in edited] and
            not check["errors"], "unexpected differences between strict receipts")
    prior.LEDGER = sha(revised)
    manifest["ledger_sha256"] = prior.LEDGER
    ledger = {r["pr"]:r for r in map(json.loads, revised.splitlines())}
    amended = prior.decide(check, strict_status, manifest, ledger, git_source)
    require(amended["amended_exit"] == 0 and len(amended["verified_exceptions"]) == 85,
            "not all reviewed exceptions passed")
    result = {"original_ledger_sha256": ORIGINAL_LEDGER, "derived_ledger_sha256": prior.LEDGER,
              "original_strict_exit":status, "derived_strict_exit":strict_status, "rows":len(ledger),
              "changed_edges":[{"parent":p,"target":t,"disposition":kind} for (p,t),kind in EXACT_CHANGES.items()],
              "amended": amended}
    (output/"amended_receipt.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    (output/"derived-ledger.jsonl").write_bytes(revised)
    print("G1 amended exit 0;", len(ledger), "rows; 3 metadata moves; 85 authenticated retained exceptions; STOP")
    print("derived ledger sha256:",prior.LEDGER)

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("seed-dir","ledger","repo","out"):
        p.add_argument("--"+k,type=lambda v:Path(v).resolve(),required=True)
    run(p.parse_args())
