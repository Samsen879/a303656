"""Verify the Wave 147 files and optionally rerun the full certificate."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

def read_json(name):
    return loads((root / name).read_text())

manifest = read_json("manifest.json")
actual = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()}
assert actual == set(manifest) | {"manifest.json"}
for name, checksum in manifest.items():
    assert sha256((root / name).read_bytes()).hexdigest() == checksum, name
scope = read_json("scope.json")
sources = read_json("source-map.json")["sources"]
assert len(sources) == 6
for row in sources:
    assert row["head"] == scope["results"][str(row["pr"])]["head"]
    data = (root / row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == row["git_blob"], row["path"]
ids = read_json("receipt-index.json")
assert ids == ["pr-1699", "pr-1700", "pr-1701", "independent"]
for name in ids:
    receipt = read_json(f"receipts/{name}.json")
    assert receipt["id"] == name and receipt["exit_code"] == 0 and receipt["wall_seconds"] > 0
    streams = {}
    for stream in ("stdout","stderr"):
        row = receipt[stream]
        streams[stream] = (root / row["path"]).read_bytes()
        assert sha256(streams[stream]).hexdigest() == row["sha256"]
    if args.full:
        actual = run(receipt["argv"], cwd=root / receipt["cwd"], capture_output=True, timeout=240)
        assert (actual.returncode, actual.stdout, actual.stderr) == (0, streams["stdout"], streams["stderr"]), name
assert scope["results"]["1699"]["rational_trace_existence"] == "open"
assert scope["results"]["1700"]["native_control_joint_mass"] == "40/43"
assert scope["results"]["1701"]["full_capture_by_block"] == [1,1372393753]
print(f"Wave 147 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else ""))
