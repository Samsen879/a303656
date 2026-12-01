"""Check the Wave 275 seal, then optionally replay all exact sources offline."""
from argparse import ArgumentParser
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
JOBS=("sources/2321/verify.py","sources/2319/verify-coupled.py","sources/2316/verify.py")


def seal():
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    assert files==set(manifest)|{"manifest.json"}
    for p,h in manifest.items():
        assert sha256((ROOT/p).read_bytes()).hexdigest()==h,p
    pins=json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins)==19
    assert {r["file"] for r in pins}=={p for p in files if p.startswith("sources/")}
    for r in pins:
        data=(ROOT/r["file"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==r["sha"]
        assert sha256(data).hexdigest()==r["sha256"]
    arc=json.loads((ROOT/"archive-excerpts/archive-pins.json").read_bytes())
    sheet=(ROOT/"archive-excerpts/O1-MANIFEST.sha256").read_bytes()
    assert sha256(sheet).hexdigest()==arc["manifest_sha256"]
    declared={p.lstrip("*").removeprefix("./"):h for h,p in (
        line.split(maxsplit=1) for line in sheet.decode().splitlines() if line.strip())}
    assert len(declared)==arc["manifest_rows"]==251 and len(arc["members"])==2
    assert arc["sha256"]=="b515e30221eb09bdeebf78700b4a321ffaf2522840e417399af163a7dd525b99"
    for r in arc["members"]:
        assert sha256((ROOT/r["local"]).read_bytes()).hexdigest()==declared[r["path"]]==r["sha256"]
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert scope["wave"]==275 and scope["effective_record"]["earliest_audited_s"]==68
    assert scope["2321"]["sufficient_unproved_primitive_remainder"]==53531111
    md=(ROOT/"README.md").read_bytes()
    assert all(c>=32 or c in (9,10) for c in md)
    assert all(t in md for t in (br"\(",br"\varphi",br"\equiv",br"\Theta"))
    lean=(REC/"2319-lean.txt").read_bytes()
    assert lean.count(b": OK\n")==3 and lean.count(b"error: Tactic \x60decide\x60")==2
    assert b"sorryAx" not in lean and lean.endswith(b"exit=0\n")
    assert all(x in lean for x in (b"GaussianCoupled.minus_forces_coupling",
                b"GaussianCoupled.simultaneous_phase_test", "17 ∣ 65".encode(),
                "8450 ∣ 88777814728".encode()))
    print("PASS sealed files, 19 Git blob pins, and the two authenticated O1 excerpts",flush=True)


def exact_python(p):
    result=run([executable,"-I","-B",str(ROOT/p)],cwd=ROOT,check=True,capture_output=True)
    assert not result.stderr,result.stderr
    return result.stdout


def published():
    return b"".join(p.encode()+b"\n"+(exact_python(p) or b"(no stdout)\n") for p in JOBS)


def replay_math():
    assert published()==(REC/"published.txt").read_bytes()
    assert exact_python("independent.py")== (REC/"independent.txt").read_bytes()
    print("PASS pinned and independent numerical, Gaussian-phase, and arithmetic ray replays",flush=True)


def normalize_tmp(raw):
    return re.sub(rb'/[^ \n:]*/tmp\.[A-Za-z0-9]+/(?=Bad\.lean:)',b'<temporary>/',raw)


def replay_lean(command):
    binary=which(command)
    if binary is None:
        raise SystemExit(f"Lean unavailable: {command}")
    binary=str(Path(binary).resolve())
    with TemporaryDirectory(prefix="wave275-lean-") as tmp:
        stage=Path(tmp)
        for n in (2271,2300,2310,2319):
            for p in (SRC/str(n)).glob("*.lean"):
                copyfile(p,stage/p.name)
        for p in ("DEPENDENCIES_SHA256SUMS","replay-coupled.sh","verify-coupled.py"):
            copyfile(SRC/"2319"/p,stage/p)
        ok=[]
        for line in (stage/"DEPENDENCIES_SHA256SUMS").read_text().splitlines():
            h,p=line.split("  ",1)
            assert sha256((stage/p).read_bytes()).hexdigest()==h,p
            ok.append(f"{p}: OK\n".encode())
        assert len(ok)==3
        result=run(["sh","replay-coupled.sh"],cwd=stage,env=os.environ|{"LEAN":binary},
                   stdout=-1,stderr=STDOUT,check=True)
        transcript=b"".join(ok)+result.stdout+b"exit=0\n"
        assert normalize_tmp(transcript)==normalize_tmp((REC/"2319-lean.txt").read_bytes())
    print("PASS clean Lean 4.28.0 coupled proof and both false mutations rejected",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without optimization so all verification assertions are enabled.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun exact Python checks")
    parser.add_argument("--lean",nargs="?",const="lean",help="run the pinned Lean 4.28.0 build")
    args=parser.parse_args()
    seal()
    if args.full:
        replay_math()
    if args.lean:
        replay_lean(args.lean)
