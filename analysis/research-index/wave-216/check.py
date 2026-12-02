"""Validate Wave 216 and optionally reproduce all eight observed receipts."""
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
scope = read("scope.json")
heads = {row["number"]:row["head_sha"] for row in scope["audited_heads"]}
heads.update({row["pr"]:row["head"] for row in scope["dependency_heads"]})
sources = read("source-map.json")["sources"]
assert len(sources) == 33 == len({row["local"] for row in sources})
for row in sources:
    assert heads[row["pr"]] == row["head"]
    b = (root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == row["git_blob"]
for n in (2043,2045):
    assert (root/f"sources/{n}/protected.py").read_bytes() == (root/"sources/1885/check.py").read_bytes()
name = "rank7_theta_trace_corestriction.py"
for n in (2044,):
    assert (root/f"sources/{n}"/name).read_bytes().rstrip(b"\n") == (
        root/"sources/1944"/name).read_bytes().rstrip(b"\n")
for name in ("batch.cpp","five.py","joint.py","q7.py","six.py"):
    assert (root/"sources/2042"/name).read_bytes() == (root/"sources/2036"/name).read_bytes()
assert (root/"sources/2042/lock.receipt").read_bytes() == (root/"receipts/pr-2042.stdout").read_bytes()
assert len(scope["git_comparisons"]) == 7 and all(
    r["status"] == "diverged" for r in scope["git_comparisons"])
ids = read("receipt-index.json")
assert len(ids) == len(set(ids)) == 8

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
print(f"Wave 216 PASS: {len(sources)} pinned blobs, {len(ids)} successful receipts" +
      ("; all replayed byte-identically" if args.full else ""))
