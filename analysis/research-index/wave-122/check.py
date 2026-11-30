"""Validate Wave 122 locally. Add --full to run all five recorded commands."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

def read_json(path):
    return loads((ROOT/path).read_text())

manifest = read_json("manifest.json")
actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file()}
assert actual == set(manifest) | {"manifest.json"}, actual ^ (set(manifest) | {"manifest.json"})
for rel, sha in manifest.items():
    assert sha256((ROOT/rel).read_bytes()).hexdigest() == sha, rel
sources = read_json("source-map.json")["sources"]
assert len(sources) == 10
for row in sources:
    data = (ROOT/row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == row["git_blob"], row["local"]

ids = read_json("receipt-index.json")
assert ids == ["pr-1578", "pr-1582", "pr-1580", "nine-and-47", "independent"]
for name in ids:
    receipt = read_json(f"receipts/{name}.json")
    assert receipt["id"] == name and receipt["exit_code"] == 0 and receipt["wall_seconds"] > 0
    streams = {}
    for stream in ("stdout", "stderr"):
        record = receipt[stream]
        streams[stream] = (ROOT/record["path"]).read_bytes()
        assert sha256(streams[stream]).hexdigest() == record["sha256"]
    if args.full:
        proc = run(receipt["argv"], cwd=ROOT/receipt["cwd"], capture_output=True, timeout=120)
        assert proc.returncode == 0 and proc.stdout == streams["stdout"] and proc.stderr == streams["stderr"], name
scope = read_json("scope.json")
assert scope["literal_rank7_C"] == "UNKNOWN (inherited)"
assert scope["results"]["1582"]["independent_census_Z1000_q_ge_1"] == 1594
assert scope["retained_finite"]["pr"] == 1560 and not scope["global_bound_changed"]
print(f"Wave 122 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else ""))
