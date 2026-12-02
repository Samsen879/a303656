"""Verify the Wave 148 evidence and optionally replay all receipts."""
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
assert len(sources) == 8
for row in sources:
    assert scope["results"][str(row["pr"])]["head"] == row["head"]
    b = (root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == row["git_blob"]
ids = read("receipt-index.json")
assert ids == ["pr-1706", "pr-1709", "pr-1708", "independent"]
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
assert scope["results"]["1706"]["old_new_jacobi"] == [1,-1]
assert scope["results"]["1709"]["peak_table_cells"] == 815409
assert scope["results"]["1708"]["synchronized_slopes"] == [7,8]
print(f"Wave 148 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else ""))
