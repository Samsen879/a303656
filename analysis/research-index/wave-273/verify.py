"""Verify the Wave 273 seal and rerun the exact sources offline."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import re
from shutil import copyfile, which
from subprocess import STDOUT, run
from sys import executable
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
SRC=ROOT/"sources"
REC=ROOT/"receipts"
PYTHON=("sources/2291/check.py","sources/2299/verify.py",
        "sources/2299/verify_signed.py","sources/2303/verify.py")


def seal():
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    assert files==set(manifest)|{"manifest.json"}
    for p,h in manifest.items():
        assert sha256((ROOT/p).read_bytes()).hexdigest()==h,p
    pins=json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins)==32
    assert {r["file"] for r in pins}=={p for p in files if p.startswith("sources/")}
    for r in pins:
        raw=(ROOT/r["file"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==r["sha"]
        assert sha256(raw).hexdigest()==r["sha256"]
    deps=Counter(r["n"] for r in pins if r["file"].endswith(".lean") and r["n"]!=2300)
    assert deps=={2254:7,2260:1,2265:1,2271:1,2286:1}
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert scope["wave"]==273 and scope["effective_record"]["earliest_audited_s"]==68
    assert scope["2299"]["sufficient_unproved_primitive_remainder"]==125842296
    md=(ROOT/"README.md").read_bytes()
    assert all(x>=32 or x in (9,10) for x in md)
    assert all(x in md for x in (br"\(",br"\mathbb",br"\nmid",br"\Gamma"))
    log=(REC/"2300-lean.txt").read_bytes()
    assert log.count(b": OK\n")==15 and b"version 4.28.0" in log
    assert b"sorryAx" not in log and log.endswith(b"exit=0\n")
    assert log.count(b"error: Tactic \x60decide\x60")==2
    assert b"LiteralD13Descent.anchor_trace_swap" in log
    assert b"D13Descent.integral_outputs_iff" in log
    print("PASS sealed files, 32 Git blob pins, and the five dependency scopes",flush=True)


def exact_python(p):
    path=ROOT/p
    q=run([executable,"-I","-B",str(path)],cwd=ROOT,check=True,capture_output=True)
    assert not q.stderr,(p,q.stderr)
    return q.stdout


def published():
    return b"".join(p.encode()+b"\n"+(exact_python(p) or b"(no stdout)\n") for p in PYTHON)


def replay_math():
    assert published()==(REC/"published.txt").read_bytes()
    assert exact_python("independent.py")== (REC/"independent.txt").read_bytes()
    print("PASS published and independent Python replays",flush=True)


def normalize_tmp(raw):
    return re.sub(rb'/[^ \n:]*/tmp\.[A-Za-z0-9]+/(?=BadDescent\.lean:)',b'<temporary>/',raw)


def replay_lean(command):
    binary=which(command)
    if binary is None:
        raise SystemExit(f"Lean unavailable: {command}")
    binary=str(Path(binary).resolve())
    with TemporaryDirectory(prefix="wave273-lean-") as tmp:
        stage=Path(tmp)
        for n in (2254,2260,2265,2271,2286,2300):
            for f in (SRC/str(n)).glob("*.lean"):
                copyfile(f,stage/f.name)
        for f in ("SOURCE_SHA256SUMS","replay-descent.sh"):
            copyfile(SRC/"2300"/f,stage/f)
        ok=[]
        for line in (stage/"SOURCE_SHA256SUMS").read_text().splitlines():
            h,p=line.split("  ",1)
            assert sha256((stage/p).read_bytes()).hexdigest()==h,p
            ok.append(f"{p}: OK\n".encode())
        assert len(ok)==15
        q=run(["sh","replay-descent.sh"],cwd=tmp,env=os.environ|{"LEAN":binary},
              check=True,stdout=-1,stderr=STDOUT)
        expect=(REC/"2300-lean.txt").read_bytes()
        assert normalize_tmp(b"".join(ok)+q.stdout+b"exit=0\n")==normalize_tmp(expect)
    print("PASS clean Lean 4.28.0 build and both false mutations rejected",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without optimization to keep all audit checks enabled.")
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",action="store_true",help="rerun all exact Python checks")
    p.add_argument("--lean",nargs="?",const="lean",help="run the pinned Lean 4.28.0 build")
    args=p.parse_args()
    seal()
    if args.full:
        replay_math()
    if args.lean:
        replay_lean(args.lean)
