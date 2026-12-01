"""Verify the sealed Wave 276 source, scope, and replay receipts offline."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
import json
from pathlib import Path
from subprocess import run
from sys import executable

ROOT = Path(__file__).resolve().parent
JOBS = (
    ("sources/2325/verify.py","sources/2297/stock13.py"),
    ("sources/2323/verify.py",),
    ("sources/2327/verify.py",),
)


def check_seal():
    all_files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    manifest = json.loads((ROOT/"manifest.json").read_bytes())
    assert all_files == set(manifest)|{"manifest.json"}
    for path,digest in manifest.items():
        assert sha256((ROOT/path).read_bytes()).hexdigest() == digest,path
    pins = json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins) == 14
    assert set(pins) == {p for p in all_files if p.startswith("sources/")}
    for path,row in pins.items():
        data=(ROOT/path).read_bytes()
        assert len(row["head"]) == 40
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == row["git_blob"],path
        assert sha256(data).hexdigest() == row["sha256"],path
    scope = json.loads((ROOT/"scope.json").read_bytes())
    assert scope["wave"] == 276
    assert scope["2325"]["passing_rows"] == [956353,5301533]
    assert scope["effective_record"]["earliest_audited_s"] == 68
    assert scope["effective_record"]["s67_sufficient_unproved_primitive_remainder"] == 53531111
    readme = (ROOT/"README.md").read_bytes()
    assert all(byte >= 32 or byte in (9,10) for byte in readme)
    assert all(x in readme for x in (br"\sqrt",br"\sum",br"\alpha"))
    print("PASS Wave 276 seal and 14 Git-pinned source blobs",flush=True)


def replay(args):
    process=run([executable,"-I","-B",*args],cwd=ROOT,capture_output=True,check=True)
    assert not process.stderr,process.stderr
    return process.stdout


def published():
    return b"".join(" ".join(args).encode()+b"\n"+replay(args) for args in JOBS)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Verification requires enabled assertions.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun the pinned and independent Python controls")
    args=parser.parse_args()
    check_seal()
    if args.full:
        assert published() == (ROOT/"receipts/published.txt").read_bytes()
        assert replay(("independent.py",)) == (ROOT/"receipts/independent.txt").read_bytes()
        print("PASS three pinned replays and independent Gaussian, endpoint and scale checks",flush=True)
