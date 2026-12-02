"""Verify the sealed Wave 277 sources, scope, and offline replays."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
import json
from pathlib import Path
from subprocess import run
from sys import executable

ROOT=Path(__file__).resolve().parent
JOBS=(
    "2331/verify.py","2336/verify.py","2321/verify.py","2299/verify.py",
    "2299/verify_signed.py","2291/check.py","2255/check.py","2267/check.py",
    "2274/check.py","2281/check.py","2288/check.py",
)


def check_seal():
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    assert files==set(manifest)|{"manifest.json"}
    for path,digest in manifest.items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
    pins=json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins)==29
    assert set(pins)=={p for p in files if p.startswith("sources/")}
    for path,row in pins.items():
        data=(ROOT/path).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"],path
        assert sha256(data).hexdigest()==row["sha256"],path
    assert pins["sources/2331/README.md"]["head"]=="e37f2624878d06e5f797431a24bd0d4d307bf843"
    assert pins["sources/2336/README.md"]["head"]=="ab50c1b3cf5e90887d6a2f60f02d5d9183a65725"
    arc=ROOT/"m1-excerpts"
    src=(arc/"MANIFEST.sha256").read_bytes()
    assert sha256(src).hexdigest()=="816773f92636644272b14d55924856ed7be35d50bdd803a01bc27f2c5ada9042"
    listed={path.lstrip("*").removeprefix("./"):digest for digest,path in
            (line.split(maxsplit=1) for line in src.decode().splitlines() if line.strip())}
    for p in (p for p in arc.rglob("*") if p.is_file() and p.name!="MANIFEST.sha256"):
        assert sha256(p.read_bytes()).hexdigest()==listed[p.relative_to(arc).as_posix()]
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert scope["2336"]["effective_s"]==67
    assert scope["2336"]["numerator_bound_at_scale_10^-18"]==224202344484609
    md=(ROOT/"README.md").read_bytes()
    assert all(c>=32 or c in (9,10) for c in md)
    assert all(x in md for x in (br"\sqrt",br"\log",br"\lfloor"))
    print("PASS Wave 277 seal, 29 Git blob pins, and authenticated M1 excerpts",flush=True)


def replay(path):
    result=run([executable,"-I","-B",path],cwd=ROOT,capture_output=True,check=True)
    assert not result.stderr,result.stderr
    return result.stdout


def published():
    return b"".join(path.encode()+b"\n"+replay("sources/"+path) for path in JOBS)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with enabled assertions.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun source and independent scripts")
    args=parser.parse_args()
    check_seal()
    if args.full:
        assert published()==(ROOT/"receipts/published.txt").read_bytes()
        assert replay("independent.py")== (ROOT/"receipts/independent.txt").read_bytes()
        print("PASS corrected subgroup and assembly, nine predecessor source checks, and independent physical transfer",flush=True)
