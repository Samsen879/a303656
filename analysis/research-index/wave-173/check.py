"""Verify pinned Wave 173 artifacts and optionally rerun the certificate suite."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from shutil import which
from subprocess import run

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

def read(path):
    return loads((root / path).read_text())

manifest = read("manifest.json")
assert {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} == (
    set(manifest) | {"manifest.json"}
)
for path, digest in manifest.items():
    assert sha256((root / path).read_bytes()).hexdigest() == digest, path

sources = read("source-map.json")["sources"]
scope = read("scope.json")
heads = {row["number"]: row["head_sha"] for row in scope["audited_heads"]}
heads.update({row["pr"]: row["head"] for row in scope["dependency_heads"]})
assert len(sources) == 9
for row in sources:
    assert heads[row["pr"]] == row["head"]
    data = (root / row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == row["git_blob"]

receipts = read("receipt-index.json")
assert receipts == ["pr-1819", "pr-1817", "pr-1818", "pr-1817-pari", "control-ecpp", "independent"]
rerun = 0
for name in receipts:
    receipt = read(f"receipts/{name}.json")
    assert receipt["id"] == name and receipt["exit_code"] == 0 and receipt["wall_seconds"] > 0
    expected = []
    for stream in ("stdout", "stderr"):
        line = receipt[stream]
        data = (root / line["path"]).read_bytes()
        assert sha256(data).hexdigest() == line["sha256"]
        expected.append(data)
    if name == "pr-1817-pari":
        assert expected == [b"1\n", b""]
        if which("gp") is None:
            continue
    if args.full:
        proc = run(receipt["argv"], cwd=root / receipt["cwd"], capture_output=True, timeout=120)
        assert (proc.returncode, proc.stdout, proc.stderr) == (0, *expected), name
        rerun += 1

assert len(scope["git_comparisons"]) == 10
assert all(row["status"] == "diverged" for row in scope["git_comparisons"])
assert scope["results"]["1817"]["literal_counts"] == [1759211, 760111]
assert scope["results"]["1818"]["minimum_slots"] == 1073364636
print(f"Wave 173 PASS: {len(sources)} pinned blobs and {len(receipts)} receipts, {rerun} replayed")
if args.full and rerun == len(receipts)-1:
    print("Original PARI receipt read; portable exact certificate replayed.")
