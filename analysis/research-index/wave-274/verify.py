"""Verify the Wave 274 seal and replay the offline inputs."""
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
PYTHON=(
    ("sources/2310/verify-controls.py",()),
    ("sources/2313/verify.py",("sources/2297/stock13.py",)),
    ("sources/2311/verify.py",()),
)
CHECKSUMS=(
    ("D13.lean","62ef255b66fb4b6691614d6fade9561db27144dff71e8afb76fdef784469d2fe"),
    ("Descent.lean","419ceb0905ee75f520202e41b585edf0e2e2bcca540b9ed6bbb403e3b61c58af"),
)


def seal():
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    assert files==set(manifest)|{"manifest.json"}
    for name,h in manifest.items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    pins=json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins)==15
    assert {r["file"] for r in pins}=={p for p in files if p.startswith("sources/")}
    for r in pins:
        raw=(ROOT/r["file"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==r["sha"]
        assert sha256(raw).hexdigest()==r["sha256"]
    log=(REC/"2310-lean.txt").read_bytes()
    assert log.count(b": OK\n")==2 and b"version 4.28.0" in log and log.endswith(b"exit=0\n")
    assert b"sorryAx" not in log and log.count(b"error: Tactic \x60decide\x60")==2
    assert all(m in log for m in (b"5 = 1", "17 ∣ 65".encode(),
              b"GaussianExtract.center_parity_gate",b"GaussianExtractControl.d13_original_products"))
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert scope["wave"]==274 and scope["2313"]["joint_base_square_and_divisor_counts"]==[[98,98,0],[4,4,0]]
    assert scope["s67_sufficient_unproved_primitive_remainder"]==125842296
    proof=(ROOT/"README.md").read_bytes()
    assert all(x>=32 or x in (9,10) for x in proof)
    for marker in (br"\(",br"\gcd",br"\bar",br"\pmod"):
        assert marker in proof
    print("PASS local seal, 15 Git blob pins, and exact theorem scopes",flush=True)


def check_python(p,args):
    result=run([executable,"-I","-B",str(ROOT/p),*map(lambda s:str(ROOT/s),args)],
               cwd=ROOT,capture_output=True,check=True)
    assert not result.stderr,result.stderr
    return result.stdout


def published():
    return b"".join(p.encode()+b"\n"+check_python(p,args) for p,args in PYTHON)


def replay_math():
    assert published()==(REC/"published.txt").read_bytes()
    assert check_python("independent.py",())==(REC/"independent.txt").read_bytes()
    print("PASS published and independent exact arithmetic",flush=True)


def normalize_tmp(raw):
    return re.sub(rb'/[^ \n:]*/tmp\.[A-Za-z0-9]+/(?=Mutation\.lean:)',b'<temporary>/',raw)


def replay_lean(command):
    binary=which(command)
    if binary is None:
        raise SystemExit(f"Lean unavailable: {command}")
    binary=str(Path(binary).resolve())
    with TemporaryDirectory(prefix="wave274-lean-") as tm:
        stage=Path(tm)
        for n in (2271,2300,2310):
            for f in (SRC/str(n)).glob("*.lean"):
                copyfile(f,stage/f.name)
        for f in ("verify-controls.py","replay-extract.sh"):
            copyfile(SRC/"2310"/f,stage/f)
        ok=[]
        for p,h in CHECKSUMS:
            assert sha256((stage/p).read_bytes()).hexdigest()==h,p
            ok.append(f"{p}: OK\n".encode())
        result=run(["sh","replay-extract.sh"],cwd=stage,env=os.environ|{"LEAN":binary},
                   stdout=-1,stderr=STDOUT,check=True)
        transcript=b"".join(ok)+result.stdout+b"exit=0\n"
        assert normalize_tmp(transcript)==normalize_tmp((REC/"2310-lean.txt").read_bytes())
    print("PASS fresh Lean 4.28.0 build, native D13 compatibility, and both false mutations",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without optimization to keep all audit assertions enabled.")
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",action="store_true",help="rerun all exact Python checks")
    p.add_argument("--lean",nargs="?",const="lean",help="run the pinned Lean 4.28.0 build")
    args=p.parse_args()
    seal()
    if args.full:
        replay_math()
    if args.lean:
        replay_lean(args.lean)
