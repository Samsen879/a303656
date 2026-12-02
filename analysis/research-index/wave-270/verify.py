"""Check the Wave 270 seal and optionally replay all archived evidence."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
import json
import os
import re
from pathlib import Path
from shutil import copyfile,which
from subprocess import STDOUT,run
from sys import executable
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources"
REC=HERE/"receipts"


def checked():
    assert __debug__
    local=json.loads((HERE/"manifest.json").read_text())
    files={p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file()}
    assert set(local)==files-{"manifest.json"}
    for file,digest in local.items():
        assert sha256((HERE/file).read_bytes()).hexdigest()==digest,file
    pins=json.loads((HERE/"source-map.json").read_text())
    scope=json.loads((HERE/"scope.json").read_text())
    assert len(pins)==19
    assert {row["file"] for row in pins}=={f for f in files if f.startswith("sources/")}
    for row in pins:
        raw=(HERE/row["file"]).read_bytes()
        assert row["ref"]==scope["heads"][str(row["n"])]
        assert sha256(raw).hexdigest()==row["sha256"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
    raw=(HERE/"README.md").read_bytes()
    assert all(v>=32 or v in (9,10) for v in raw)
    assert all(u in raw for u in (br"\(",br"\gcd",br"\equiv",br"\sum"))
    lean=(REC/"2271-lean.txt").read_bytes()
    assert b"version 4.28.0" in lean and b"sorryAx" not in lean and lean.endswith(b"exit=0\n")
    assert lean.count(b"proved that the proposition")==2 and b"oriented_trace_rigidity" in lean
    receipt=(REC/"o3-archive.txt").read_bytes()
    assert receipt.count(b"PASS ")==14 and b"Literal C as two squares: UNKNOWN" in receipt
    print("PASS seal, immutable Git blob/file pins, archive and raw theorem receipts",flush=True)


def replay_python():
    cases=((SRC/"2275/A303656_O3_core_verify.py","2275-core",()),
           (SRC/"2275/full_ideal_gate.py","2275-full",()),
           (HERE/"archive_replay.py","o3-archive",()),
           (HERE/"independent_o3.py","o3-independent",()),
           (HERE/"independent_controls.py","controls-independent",()),
           (SRC/"2264/split306.py","2264",(SRC/"2264/stock13.py",)),
           (SRC/"2268/check.py","2268",()),
           (SRC/"2269/correct306.py","2269",(SRC/"2269/stock13.py",)),
           (SRC/"2270/resonance.py","2270",()))
    for path,receipt,args in cases:
        proc=run([executable,"-I","-B",str(path),*map(str,args)],cwd=HERE,capture_output=True,check=True)
        expected=(REC/(receipt+".txt")).read_bytes()
        assert proc.stdout==expected and not proc.stderr,receipt
        print("PASS",receipt,flush=True)


def diagnostic_path(raw):
    return re.sub(rb"/[^ \n:]*/tmp\.[A-Za-z0-9]+/(?=Mutation\.lean:)",b"<temporary>/",raw)


def lean_replay(command):
    binary=which(command)
    if binary is None:
        raise SystemExit(f"Lean unavailable: {command}")
    binary=str(Path(binary).resolve())
    with TemporaryDirectory(prefix="wave270-lean-") as tmp:
        for file in ("D13.lean","Control.lean","replay.sh"):
            copyfile(SRC/"2271"/file,Path(tmp)/file)
        proc=run(["sh","replay.sh"],cwd=tmp,env=os.environ|{"LEAN":binary},
                 stdout=-1,stderr=STDOUT,check=True)
        assert diagnostic_path(proc.stdout+b"exit=0\n")==diagnostic_path((REC/"2271-lean.txt").read_bytes())
    print("PASS pinned Std-only Lean 4.28.0 and both negative D13 mutations",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization to keep the proof checks enabled.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun all exact arithmetic and O3 archive checks")
    parser.add_argument("--lean",nargs="?",const="lean",help="rerun with Lean 4.28.0")
    args=parser.parse_args()
    checked()
    if args.full:
        replay_python()
    if args.lean:
        lean_replay(args.lean)
