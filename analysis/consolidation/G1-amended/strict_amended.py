#!/usr/bin/env python3
"""Narrow G1 policy overlay; never edits or replaces the frozen validator."""
import argparse
import hashlib
import json
import io
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from collections import Counter

BASE = "ed34698ca371652f536be4c72ad487fc2eb1c926"
LEDGER = "af44fecc5b102b94218d11a7be6ccf0857761afe286fc369fc6afc0b284aea3b"
FROZEN = {
    "tools/validate_ledger.py": "7bb1c9b689d2460344624c040534b0d20c60483007d2fb67d33a8c72a41d2794",
    "tools/ledger_lib.py": "c9aa70aa5571858120130dc420fafcca63462e36f284177cb6ef77646f62743d",
    "seed/ledger_seed.jsonl.xz": "c4eb112f430f3ac82742d98234375a1e6b926e05cd5f0bd1988fb7458c941f2d",
    "seed/digests.jsonl.xz": "e93c38844bf3bccee14f71cfa2af1d9cb572a1c9999e45e28d20fe86c81ac8ed",
    "schema/route_taxonomy.json": "1ffbe1e0bbc391c0e02f8c8ad278021e01cc9e099c88f26f33cf1be26e9f8fd5",
}
SHA = re.compile(r"[a-f0-9]{40}")
WARNING = re.compile(r"spine #(\d+) depends on SUPPORTING #(\d+) \(promote or justify in notes\)")

def hexdigest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def same_shape(x, keys):
    return isinstance(x, dict) and set(x) == set(keys.split())

def uniq(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate JSON key: " + k)
        out[k] = v
    return out

def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=uniq)

def verify_quote(x, pin, object_bytes):
    if not same_shape(x, "ref path blob line quote") or x["ref"] != pin:
        raise ValueError("missing fields or source ref does not match the ledger head")
    path = x["path"]
    if (not isinstance(path, str) or not path or path.startswith("/") or
        any(seg in {"", ".", ".."} for seg in path.split("/")) or
        any(ord(c) < 32 or c == ":" for c in path)):
        raise ValueError("unsafe or invalid source path")
    if (not isinstance(x["blob"], str) or not SHA.fullmatch(x["blob"]) or
        type(x["line"]) is not int or x["line"] < 1):
        raise ValueError("invalid blob or source line")
    q = x["quote"]
    if not isinstance(q, str) or not q.strip() or "\n" in q:
        raise ValueError("quote must be a nonempty single-line verbatim fragment")
    raw = object_bytes(pin, path)
    oid = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if oid != x["blob"]:
        raise ValueError("historical blob mismatch")
    lines = raw.decode("utf-8").split("\n")
    if x["line"] > len(lines) or q not in lines[x["line"] - 1]:
        raise ValueError("historical quote mismatch")

def decide(report, exit_code, manifest, ledger, object_bytes):
    """The original report is retained byte-for-byte separately."""
    errors, warnings, problems = report["errors"], report["warnings"], []
    if not (isinstance(errors, list) and isinstance(warnings, list) and
            all(isinstance(w, str) for w in errors + warnings)):
        raise ValueError("invalid frozen diagnostic list")
    if any(type(report["summary"][k]) is not int for k in ("errors", "warnings")):
        raise ValueError("invalid frozen diagnostic count")
    if exit_code not in [0,1] or bool(exit_code) != bool(errors or warnings):
        problems.append("unexpected frozen validator exit")
    if report["summary"]["errors"] != len(errors) or report["summary"]["warnings"] != len(warnings):
        problems.append("inconsistent frozen report counts")
    if not same_shape(manifest, "schema integration ledger_sha256 edges") or (
        manifest["schema"],manifest["integration"],manifest["ledger_sha256"]) != (1,BASE,LEDGER) or type(manifest["schema"]) is not int:
        raise ValueError("exception manifest does not match approved snapshot")
    if not isinstance(manifest["edges"], list):
        raise ValueError("edges must be a list")
    counts = Counter(warnings)
    allowed = {}
    seen = set()
    for e in manifest["edges"]:
        if not same_shape(e, "parent target verdict scope parent_source target_source"):
            raise ValueError("unexpected edge receipt shape")
        p,t = e["parent"],e["target"]
        if type(p) is not int or type(t) is not int or (p,t) in seen:
            raise ValueError("bad or duplicate edge")
        seen.add((p,t))
        old = f"spine #{p} depends on SUPPORTING #{t} (promote or justify in notes)"
        if counts[old] != 1:
            raise ValueError(f"stale or ambiguous edge #{p} -> #{t}")
        a,b = ledger[p],ledger[t]
        if a["status"] != "SPINE_CANDIDATE" or b["status"] != "SUPPORTING" or t not in a["depends_on_prs"]:
            raise ValueError("receipt contradicts pinned ledger")
        if e["verdict"] != "LOAD_BEARING" or not isinstance(e["scope"],str) or not e["scope"].strip():
            raise ValueError("exception requires a positive review and explicit scope")
        verify_quote(e["parent_source"],a["head_sha"],object_bytes)
        verify_quote(e["target_source"],b["head_sha"],object_bytes)
        allowed[old] = [p,t]
    blocking = [w for w in warnings if w not in allowed]
    return {"frozen_exit":exit_code, "errors":errors, "policy_errors":problems,
            "verified_exceptions":list(allowed.values()), "blocking_warnings":blocking,
            "amended_exit":int(bool(errors or problems or blocking))}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ["seed-dir","ledger","repo","manifest","out"]:
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--manifest-sha256", required=True)
    args = p.parse_args()
    s,l,r,m,out = args.seed_dir.resolve(),args.ledger.resolve(),args.repo.resolve(),args.manifest.resolve(),args.out.resolve()
    if out in {l,m,*(s/x for x in FROZEN)} or out.with_suffix(".frozen.json") in {l,m,*(s/x for x in FROZEN)}:
        raise ValueError("output must not overwrite inputs")
    for file, sha in FROZEN.items():
        if hexdigest(s/file) != sha:
            raise ValueError("frozen input changed: " + file)
    if hexdigest(l) != LEDGER:
        raise ValueError("ledger bytes changed")
    if not re.fullmatch(r"[a-f0-9]{64}", args.manifest_sha256) or hexdigest(m) != args.manifest_sha256:
        raise ValueError("exception manifest bytes changed")
    manifest_bytes = m.read_bytes()
    if hashlib.sha256(manifest_bytes).hexdigest() != args.manifest_sha256:
        raise ValueError("manifest changed while reading")
    manifest = json.load(io.StringIO(manifest_bytes.decode("utf-8")), object_pairs_hook=uniq)
    env = dict(os.environ,GIT_NO_REPLACE_OBJECTS="1",GIT_NO_LAZY_FETCH="1")
    cache = {}
    def source(ref,path):
        if not SHA.fullmatch(ref):
            raise ValueError("invalid ref")
        k = (ref,path)
        if k not in cache:
            q = subprocess.run(["git","-C",str(r),"show",f"{ref}:{path}"],capture_output=True,env=env)
            if q.returncode:
                raise ValueError(f"historical source unavailable: {ref}:{path}")
            cache[k] = q.stdout
        return cache[k]
    with tempfile.TemporaryDirectory() as td:
        original = Path(td)/"frozen.json"
        cmd = [sys.executable,"-B",str(s/"tools/validate_ledger.py"),
               "--seed",str(s/"seed/ledger_seed.jsonl.xz"),"--digests",str(s/"seed/digests.jsonl.xz"),
               "--taxonomy",str(s/"schema/route_taxonomy.json"),"--full","--strict","--repo",str(r),
               "--json",str(original),str(l)]
        q = subprocess.run(cmd,env=env,capture_output=True,text=True)
        if not original.is_file():
            raise RuntimeError("frozen validator did not produce a report: " + q.stderr[-500:])
        out.with_suffix(".frozen.json").write_bytes(original.read_bytes())
        rep = read(original)
    for file, sha in FROZEN.items():
        if hexdigest(s/file) != sha:
            raise ValueError("frozen input changed during validation: " + file)
    ledger_bytes = l.read_bytes()
    if hashlib.sha256(ledger_bytes).hexdigest() != LEDGER:
        raise ValueError("ledger changed during validation")
    ledger = {x["pr"]:x for x in (json.loads(y,object_pairs_hook=uniq) for y in ledger_bytes.decode("utf-8").splitlines())}
    try:
        result = decide(rep,q.returncode,manifest,ledger,source)
    except (ValueError,KeyError,TypeError) as exc:
        result = {"frozen_exit":q.returncode, "errors":rep["errors"],
                  "verified_exceptions":[], "blocking_warnings":rep["warnings"],
                  "policy_errors":[str(exc)],"amended_exit":1}
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in result.items()}))
    return result["amended_exit"]

if __name__ == "__main__":
    sys.exit(main())
