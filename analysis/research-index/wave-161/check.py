"""Verify the Wave 161 evidence and optionally replay all receipts."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run

root = Path(__file__).resolve().parent
p = ArgumentParser(description=__doc__)
p.add_argument("--full", action="store_true")
args = p.parse_args()

def read(name):
    return loads((root/name).read_text())

manifest = read("manifest.json")
assert {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} == set(manifest) | {"manifest.json"}
for path, digest in manifest.items():
    assert sha256((root/path).read_bytes()).hexdigest() == digest, path
sources = read("source-map.json")["sources"]
scope = read("scope.json")
assert len(sources) == 13
for row in sources:
    expected = scope["results"].get(str(row["pr"]))
    if expected:
        assert expected["head"] == row["head"]
    b = (root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == row["git_blob"]
ids = read("receipt-index.json")
assert ids == ["pr-1765", "pr-1766", "pr-1763", "independent"]
for name in ids:
    r = read(f"receipts/{name}.json")
    assert r["id"] == name and r["exit_code"] == 0 and r["wall_seconds"] > 0
    expected = []
    for stream in ("stdout","stderr"):
        row = r[stream]
        data = (root/row["path"]).read_bytes()
        assert sha256(data).hexdigest() == row["sha256"]
        expected.append(data)
    if args.full:
        out = run(r["argv"],cwd=root/r["cwd"],capture_output=True,timeout=120)
        assert (out.returncode,out.stdout,out.stderr) == (0,*expected), name
assert scope["results"]["1763"]["actual_valuation"] == 1
assert scope["results"]["1763"]["aggregate_valuation"] == 2
assert scope["results"]["1766"]["minimum_ratio"] == "385829/3557"
assert scope["results"]["1765"]["energy_over_mu_square"]["7*19*31"] == "5313038/23235684451875"
assert all(row["status"] == "diverged" for row in scope["git_comparisons"])
print(f"Wave 161 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else ""))
