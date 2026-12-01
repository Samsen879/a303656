"""Validate Wave 146 locally. Add --full to run all five recorded commands."""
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
assert len(sources) == 6
for row in sources:
    data = (ROOT/row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == row["git_blob"], row["local"]

ids = read_json("receipt-index.json")
assert ids == ['pr-1695', 'pr-1696', 'pr-1655', 'pr-1692', 'independent']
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
assert scope["results"]["1695"]["excluded_in_this_wave"] == list(range(11,16))
assert scope["results"]["1695"]["degree_16_mod8_g_only_per_row"] == 16384
assert scope["results"]["1696"]["complete_whole_block_assignments_rejected_for_height"] == 32
assert scope["results"]["1696"]["full_crt_integer_solution"] == "open"
assert scope["literal_rank7_C"] == "UNKNOWN"
print(f"Wave 146 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else ""))
