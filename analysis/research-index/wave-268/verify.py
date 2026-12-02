"""Verify Wave 268 immutable file pins, then optionally replay its evidence."""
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

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "sources"
RECEIPTS = HERE / "receipts"


def check_seal():
    manifest = json.loads((HERE/"manifest.json").read_text())
    files = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file()}
    assert set(manifest) == files - {"manifest.json"}
    for name, digest in manifest.items():
        assert sha256((HERE/name).read_bytes()).hexdigest() == digest, name
    scope = json.loads((HERE/"scope.json").read_text())
    pins = json.loads((HERE/"source-map.json").read_text())
    assert len(pins) == 22
    assert {e["file"] for e in pins} == {name for name in files if name.startswith("sources/")}
    for e in pins:
        raw = (HERE/e["file"]).read_bytes()
        assert e["ref"] == scope["heads"][str(e["n"])]
        assert sha256(raw).hexdigest() == e["sha256"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == e["sha"], e["file"]
    md = (HERE/"README.md").read_bytes()
    assert all(b >= 32 or b in (9,10) for b in md)
    assert all(marker in md for marker in (br"\(", br"\gcd", br"\zeta", br"\psi"))
    assert scope["native_analytic"]["determinant"] == 3**12-3**10
    for n, files in ((2254,("BadNative","ShortTrial","MissingDivisor")),(2260,("WrongSign",))):
        saved = (RECEIPTS/f"{n}-lean.txt").read_bytes()
        assert b"version 4.28.0" in saved and b"sorryAx" not in saved
        assert saved.count(b"Tactic " + bytes([96]) + b"decide" + bytes([96])) == len(files)
        assert all(f"{name}.lean:".encode() in saved for name in files)
        assert saved.endswith(b"exit=0\n")
    print("PASS manifest, 22 Git blob pins, raw TeX and recorded Lean outcomes",flush=True)


def replay_python():
    for n,name in ((2252,"switch.py"),(2253,"support.py"),(2255,"check.py")):
        proc = run([executable,"-I","-B",str(SOURCE/str(n)/name)],cwd=HERE,capture_output=True,check=True)
        raw = (RECEIPTS/f"{n}.txt").read_bytes()
        if n == 2255:
            assert proc.stdout == b""
            assert raw == b"PASS: pinned exact Fraction replay (source is silent)\n"
        else:
            assert proc.stdout == raw, n
        assert not proc.stderr
        print("PASS",n,flush=True)
    independent = run([executable,"-I","-B","independent.py"],cwd=HERE,capture_output=True,check=True)
    assert not independent.stderr and independent.stdout == (RECEIPTS/"independent.txt").read_bytes()
    print("PASS independent arithmetic, CRT, Fourier trace-norm, signs and ledger",flush=True)


def normalized(text):
    """Ignore only mktemp's directory component in compiler diagnostics."""
    return re.sub(rb"/[^ \n:]*/tmp\.[A-Za-z0-9]+/(?=(BadNative|ShortTrial|MissingDivisor|WrongSign)\.lean:)",
                  b"<temporary>/", text)


def replay_lean(command):
    found = which(command)
    if found is None:
        raise SystemExit(f"Lean executable unavailable: {command}")
    binary = str(Path(found).resolve())
    version = run([binary,"--version"],capture_output=True,check=True).stdout
    assert b"version 4.28.0" in version and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in version, version
    env = os.environ | {"LEAN": binary}
    with TemporaryDirectory(prefix="wave268-") as tmp:
        work = Path(tmp)
        for n in (2254,2260):
            for source in (SOURCE/str(n)).iterdir():
                if source.suffix in (".py",".lean",".sh"):
                    copyfile(source,work/source.name)
        for n, script in ((2254,"replay-literal.sh"),(2260,"replay-geometry.sh")):
            proc = run(["sh",script],cwd=work,env=env,stdout=-1,stderr=STDOUT,check=True)
            expected = (RECEIPTS/f"{n}-lean.txt").read_bytes()
            assert normalized(proc.stdout+b"exit=0\n") == normalized(expected), proc.stdout
            print("PASS",n,"Lean 4.28.0, including negative controls",flush=True)
        py = run([executable,"-B","geometry_check.py"],cwd=work,capture_output=True,check=True)
        assert not py.stderr and py.stdout == (RECEIPTS/"2260-python.txt").read_bytes()
        print("PASS pinned geometry arithmetic and inert residues",flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun pinned arithmetic and independent controls")
    parser.add_argument("--lean",nargs="?",const="lean",help="rerun both formal certificates with Lean 4.28.0")
    args = parser.parse_args()
    check_seal()
    if args.full:
        replay_python()
    if args.lean:
        replay_lean(args.lean)
