"""Verify the Wave 271 manifest and replay the pinned local evidence."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import re
from shutil import copyfile, which
from subprocess import run, STDOUT
from sys import executable
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
SRC=ROOT/"sources"
REC=ROOT/"receipts"


def seal():
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    assert files==set(manifest)|{"manifest.json"}
    for path,h in manifest.items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==h,path
    sources=json.loads((ROOT/"source-map.json").read_bytes())
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert len(sources)==24 and scope["wave"]==271
    assert {r["file"] for r in sources}=={f for f in files if f.startswith("sources/")}
    for r in sources:
        raw=(ROOT/r["file"]).read_bytes()
        assert r["ref"]==scope["heads"][str(r["n"])]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==r["sha"],r["file"]
        assert sha256(raw).hexdigest()==r["sha256"],r["file"]
    proof=(ROOT/"README.md").read_bytes()
    assert all(c>=32 or c in (9,10) for c in proof)
    assert all(marker in proof for marker in (br"\(",br"\det",br"\log",br"\gcd",br"\equiv"))
    lean=(REC/"2286-lean.txt").read_bytes()
    assert b"version 4.28.0" in lean and b"sorryAx" not in lean and lean.endswith(b"exit=0\n")
    assert (b"LiteralD13Anchor.lift_at_anchor" in lean
            and b"restoring 647 preserves a*b but fails" in lean
            and lean.count(b"error: Tactic \x60decide\x60")==1)
    archive=(REC/"archives.txt").read_bytes()
    assert archive.count(b": PASS ")==7 and b'"e73_residue": 17108403' in archive
    print("PASS sealed files, all Git blob pins, and raw theorem receipts",flush=True)


def canonical_time(raw):
    return re.sub(rb'("(?:elapsed_)?seconds": )[0-9.eE+-]+',rb'\g<1><elapsed>',raw)


def replay_python():
    cases=((SRC/"2276/verify_o4.py","2276",False),
           (SRC/"2283/O5_minimal.py","2283",True),
           (ROOT/"independent.py","independent",False),
           (ROOT/"archive_replay.py","archives",True))
    for source,name,time in cases:
        result=run([executable,"-I","-B",str(source)],cwd=ROOT,capture_output=True,check=True)
        expected=(REC/(name+".txt")).read_bytes()
        if time:
            assert canonical_time(result.stdout)==canonical_time(expected),name
        else:
            assert result.stdout==expected,name
        assert not result.stderr,(name,result.stderr)
        print("PASS",name,flush=True)


def canonical_lean(raw):
    return re.sub(rb'/[^ \n:]*/tmp\.[A-Za-z0-9]+/(?=Unsplit\.lean:)',b'<temporary>/',raw)


def replay_lean(command):
    binary=which(command)
    if binary is None:
        raise SystemExit(f"Lean unavailable: {command}")
    binary=str(Path(binary).resolve())
    with TemporaryDirectory(prefix="wave271-lean-") as tmp:
        for pr in ("2254","2260","2265","2271","2286"):
            for source in (SRC/pr).glob("*.lean"):
                copyfile(source,Path(tmp)/source.name)
        copyfile(SRC/"2286/replay-anchor.sh",Path(tmp)/"replay-anchor.sh")
        result=run(["sh","replay-anchor.sh"],cwd=tmp,env=os.environ|{"LEAN":binary},
                   stdout=-1,stderr=STDOUT,check=True)
        expected=(REC/"2286-lean.txt").read_bytes()
        assert canonical_lean(result.stdout+b"exit=0\n")==canonical_lean(expected)
    print("PASS pinned Lean 4.28.0 kernel and restoring-647 rejection",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without optimization to keep the proof checks enabled.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun exact Python and archive checks")
    parser.add_argument("--lean",nargs="?",const="lean",help="rerun with Lean 4.28.0")
    args=parser.parse_args()
    seal()
    if args.full:
        replay_python()
    if args.lean:
        replay_lean(args.lean)
