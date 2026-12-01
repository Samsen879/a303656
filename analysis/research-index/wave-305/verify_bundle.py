"""Authenticate the immutable evidence and rerun the Wave 305 certificates."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
prior = root / "sources" / "wave295"
parser = ArgumentParser()
parser.add_argument("--full", action="store_true")
args = parser.parse_args()


def git_blob(path):
    data = path.read_bytes()
    return sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


manifest = json.loads((root / "manifest.json").read_bytes())
assert set(manifest) == {
    str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p != root / "manifest.json"
}
for name, digest in manifest.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest, name

for row in json.loads((root / "indices" / "blob-pins.json").read_bytes()):
    path = root / "sources" / str(row["pr"]) / Path(*Path(row["path"]).parts[2:])
    assert git_blob(path) == row["sha"], path
readback = root / "sources" / "wave295-repository-manifest.json"
assert git_blob(readback) == "aa347a7d77a468145703591fe56264b1ffbd7801"
assert json.loads(readback.read_bytes()) == json.loads((prior / "manifest.json").read_bytes())

upstream = (root / "sources" / "2447" / "root-receipt.txt").read_bytes()
receipts = root / "receipts"
assert upstream == (receipts / "2447.txt").read_bytes()
assert b"\n".join((receipts / "independent.txt").read_bytes().splitlines()[-2:]) + b"\n" == upstream
old_rows = (prior / "receipts" / "window.txt").read_text().splitlines()
new_rows = upstream.decode().splitlines()
for previous, new, tally in zip((old_rows[0], old_rows[3]), new_rows, (908243, 1108890)):
    a, b = previous.split(), new.split()
    assert a[:3] == b[:3] and b[1:3] == ["62", "1458936283"]
    assert int(a[3]) - int(b[3]) == int(a[-1]) - int(b[-1]) == tally
    assert int(b[-1]) == 224201585006408 + int(b[3]) + 2

subprocess.run([sys.executable, "-IB", str(prior / "verify_bundle.py")], cwd=root, check=True)
print(f"PASS {len(manifest)} file hashes, exact predecessor pins, caps and comparison", flush=True)

if args.full:
    def run(job):
        argv, expect = job
        actual = subprocess.check_output([sys.executable, "-IB", *map(str, argv)], cwd=root)
        assert actual == (receipts / expect).read_bytes(), expect
    source = root / "sources" / "2447" / "replay.py"
    inputs = prior / "sources"
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(run, [
            ([source, inputs / "wave290" / "window.py", inputs / "posterior.json"], "2447.txt"),
            ([root / "independent.py"], "independent.txt"),
        ]))
    print("PASS both full order-panel reconstructions and both exact physical scalers")
