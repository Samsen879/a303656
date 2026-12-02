"""Verify and replay the pinned Wave 174 local bundle."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

def read(name):
    return loads((root / name).read_text())

manifest = read("manifest.json")
assert {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} == set(manifest) | {"manifest.json"}
for name, digest in manifest.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest, name

scope = read("scope.json")
heads = {row["number"]:row["head_sha"] for row in scope["audited_heads"]}
heads.update({row["pr"]:row["head"] for row in scope["dependency_heads"]})
sources = read("source-map.json")["sources"]
assert len(sources) == 7
for row in sources:
    assert heads[row["pr"]] == row["head"]
    data = (root / row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == row["git_blob"]

ids = read("receipt-index.json")
assert ids == ["pr-1823", "pr-1822", "pr-1824", "independent"]
for name in ids:
    receipt = read(f"receipts/{name}.json")
    assert receipt["id"] == name and receipt["exit_code"] == 0 and receipt["wall_seconds"] > 0
    expected = []
    for stream in ("stdout", "stderr"):
        row = receipt[stream]
        data = (root / row["path"]).read_bytes()
        assert sha256(data).hexdigest() == row["sha256"]
        expected.append(data)
    if args.full:
        out = run(receipt["argv"], cwd=root / receipt["cwd"], capture_output=True, timeout=120)
        assert (out.returncode, out.stdout, out.stderr) == (0, *expected), name

assert len(scope["git_comparisons"]) == 10 and all(
    edge["status"] == "diverged" for edge in scope["git_comparisons"]
)
assert scope["results"]["1823"]["per_pattern_log_powers"] == ["3", "9/2", "9/2", "6"]
assert scope["results"]["1822"]["frozen_valuations"] == [2,2,1]
assert scope["results"]["1824"]["frozen_nonsquares"] == [[5,2],[53,35]]
print(f"Wave 174 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all replayed" if args.full else ""))
