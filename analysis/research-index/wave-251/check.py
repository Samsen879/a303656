"""Validate Wave 251 and optionally reproduce the observed receipts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

def read(name):
    return loads((root/name).read_text())

manifest = read("manifest.json")
actual = {str(f.relative_to(root)) for f in root.rglob("*") if f.is_file()}
assert actual == set(manifest) | {"manifest.json"}, actual ^ (set(manifest) | {"manifest.json"})
for name, digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest() == digest, name
archive = read("archive-inputs.json")
archive_manifest = {name:tag for tag,name in (
    line.split(maxsplit=1) for line in (root/"archive/MANIFEST.sha256").read_text().splitlines()
)}
assert (root/"archive/MANIFEST.sha256").read_bytes() == (root/"sources/2138/MANIFEST.sha256").read_bytes()
for name,tag in archive.items():
    assert sha256((root/"archive"/name).read_bytes()).hexdigest()==tag
    if name!="MANIFEST.sha256":
        assert archive_manifest[name]==tag
scope = read("scope.json")
heads = {row["pr"]:row["head"] for row in scope["dependency_heads"]}
heads.update({row["number"]:row["head_sha"] for row in scope["audited_heads"]})
sources = read("source-map.json")["sources"]
assert len(sources) == 19 == len({row["local"] for row in sources})
for row in sources:
    assert heads[row["pr"]] == row["head"]
    b = (root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == row["git_blob"]
ids = read("receipt-index.json")
assert len(ids) == len(set(ids)) == 10

def check_receipt(name):
    r = read(f"receipts/{name}.json")
    assert r["id"] == name and r["exit_code"] == 0 and r["wall_seconds"] > 0
    expected = []
    for stream in ("stdout","stderr"):
        row = r[stream]
        b = (root/row["path"]).read_bytes()
        assert sha256(b).hexdigest() == row["sha256"]
        expected.append(b)
    if args.full:
        proc = run(r["argv"], cwd=root/r["cwd"], capture_output=True, timeout=900)
        assert proc.returncode == 0 and (proc.stdout,proc.stderr) == tuple(expected), name

with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(check_receipt, ids))
print(f"Wave 251 PASS: {len(sources)} pinned blobs, {len(ids)} successful receipts" +
      ("; all replayed byte-identically" if args.full else ""))
