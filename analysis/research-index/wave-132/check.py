"""Validate Wave 132 locally. Add --full to run all three recorded commands."""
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
assert len(sources) == 9
for row in sources:
    data = (ROOT/row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == row["git_blob"], row["local"]

ids = read_json("receipt-index.json")
assert ids == ['pr-1633', 'pr-1634', 'independent']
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
assert scope["literal_rank7_C"] == "UNKNOWN"
assert scope["retained_effective"]["threshold"] == "2^(2^328)"
primary = scope["results"]["1633"]
assert primary["scaled"]["exponent_bits"] == 1072
assert primary["scaled"]["total_actual_marker_reads"] == 49
assert primary["original"]["marker_primes"] == [53]
independent = (ROOT/"receipts/independent.stdout").read_text().splitlines()
rows = [line.split() for line in independent if line.startswith("scaled row ")]
assert [int(row[2]) for row in rows] == primary["scaled"]["marker_primes"]
assert [row[4] for row in rows] == primary["scaled"]["valuations"]
print(f"Wave 132 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else ""))
