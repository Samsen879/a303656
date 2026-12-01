"""Verify the local Wave 312 seal and replay its mathematical arithmetic."""
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
def read(path):
    return (ROOT/path).read_bytes()
def load(path):
    return json.loads(read(path))
def digest(path):
    return sha256(read(path)).hexdigest()
def git_blob(path):
    raw = read(path)
    return sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()

def replay(script, *args, receipt=None):
    run = subprocess.run([sys.executable, "-IB", script, *args], cwd=ROOT,
                         check=True, capture_output=True)
    assert not run.stderr, (script,run.stderr)
    if receipt is not None:
        assert run.stdout == read(receipt), (script,run.stdout)
    if run.stdout:
        sys.stdout.write(run.stdout.decode())

manifest = load("manifest.json")
local = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
         and p.name!=".git" and "__pycache__" not in p.parts
         and p != ROOT/"manifest.json"}
assert set(manifest)==local, (set(manifest)-local,local-set(manifest))
for path,expected in manifest.items():
    assert digest(path)==expected,path
deps = load("indices/dependencies.json")
assert deps["frozen_main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
assert deps["heads"]["2465"]=="8c3ce0f59043957f4b956d0f3e1528f125435434"
assert deps["heads"]["2466"]=="307bbd701387496aa770bca16444048a66396230"
for source in load("indices/blobs.json"):
    assert source["ref"]==deps["heads"][str(source["pr"])]
    assert git_blob(source["file"])==source["sha"], source["file"]
for path,expected in deps["proof_blobs"].items():
    assert git_blob(path)==expected,path
for path,expected in deps["archive_sha256"].items():
    assert digest(path)==expected,path
arch = "sources/wave-309"
for path,expected in load(arch+"/manifest.json").items():
    assert digest(arch+"/"+path)==expected,path
assert all(ch>=32 or ch in (9,10) for ch in read("README.md"))
assert read("receipts/2465-low.txt")+read("receipts/2465-invoice.txt")==read("sources/2465/root-receipt.txt")
assert read("receipts/2466.txt")==read("sources/2466/root-receipt.txt")
if "--quick" not in sys.argv:
    replay("sources/2465/guards_1850.py")
    replay("independent_window.py",receipt="receipts/independent-window.txt")
    replay("sources/2466/verify.py",receipt="receipts/2466.txt")
    replay("independent_local.py",receipt="receipts/independent-local.txt")
    replay("sources/2465/invoice.py",arch,receipt="receipts/2465-invoice.txt")
if "--full" in sys.argv:
    replay("sources/2465/low_degree.py",receipt="receipts/2465-low.txt")
    replay("independent_scan.py",receipt="receipts/independent-scan.txt")
print("Wave 312 seal verified",len(manifest),"files")
