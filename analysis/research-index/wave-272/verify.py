"""Verify the Wave 272 seal and optionally rerun its offline evidence."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
import json
from pathlib import Path
from subprocess import run
from sys import executable

ROOT=Path(__file__).resolve().parent
REC=ROOT/"receipts"
SCRIPTS=(
    "sources/2233/tower_phase_67.py",
    "sources/2255/check.py",
    "sources/2267/check.py",
    "sources/2274/check.py",
    "sources/2281/check.py",
    "sources/2288/check.py",
    "sources/2291/check.py",
    "sources/2295/verify.py",
    "sources/2298/verify.py",
    "independent.py",
)


def check_seal():
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    assert files==set(manifest)|{"manifest.json"}
    for file,digest in manifest.items():
        assert sha256((ROOT/file).read_bytes()).hexdigest()==digest,file
    pins=json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins)==24
    assert {row["file"] for row in pins}=={f for f in files if f.startswith("sources/")}
    for row in pins:
        data=(ROOT/row["file"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["sha"],row
        assert sha256(data).hexdigest()==row["sha256"],row
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert scope["wave"]==272 and scope["effective_record"]["earliest_audited_s"]==68
    assert scope["2291"]["sufficient_unproved_primitive_remainder"]==130689130
    report=(ROOT/"README.md").read_bytes()
    assert all(c>=32 or c in (9,10) for c in report)
    assert all(symbol in report for symbol in (br"\(",br"\log",br"\rho",br"\alpha"))
    print("PASS Wave 272 manifest and 24 immutable Git blob pins",flush=True)


def offline_output(paths):
    for rel in paths:
        path=ROOT/rel
        p=run([executable,"-I","-B",str(path)],cwd=path.parent,capture_output=True,check=True)
        assert p.stderr==b"", (rel,p.stderr)
        yield rel.encode()+b"\n"+(p.stdout if p.stdout else b"(no stdout)\n")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without optimization to keep all audit checks enabled.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun all offline checks")
    args=parser.parse_args()
    check_seal()
    if args.full:
        published=b"".join(offline_output(SCRIPTS[:-1]))
        assert published==(REC/"published.txt").read_bytes()
        independent=next(offline_output(SCRIPTS[-1:]))
        assert independent==b"independent.py\n"+(REC/"independent.txt").read_bytes()
        print("PASS nine pinned replays and all independent arithmetic and physical controls")
