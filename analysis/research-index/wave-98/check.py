from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent

def read(path):
    return loads((ROOT / path).read_text())

def main():
    for path, digest in read("manifest.json").items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    sources = read("source-map.json")["sources"]
    for row in sources:
        raw = (ROOT / row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == row["git_blob"], row
    assert (ROOT / "sources/pr-1434/base_plane_verify.py").read_bytes() == (
        ROOT / "sources/pr-1400/verify.py").read_bytes()
    receipts = read("receipt-index.json")
    assert {r["id"] for r in receipts} == {
        "independent", "pr-213", "pr-1419", "pr-1430", "pr-1434", "pr-1436"
    }
    for row in receipts:
        assert row["exit_code"] == 0 and row["wall_seconds"] > 0, row
        result = run([sys.executable, *row["argv"][1:]],
                     cwd=ROOT / row["cwd"], capture_output=True, check=True)
        for name in ("stdout", "stderr"):
            stream = row[name]
            assert sha256((ROOT / stream["path"]).read_bytes()).hexdigest() == stream["sha256"]
            assert sha256(getattr(result, name)).hexdigest() == stream["sha256"], row
    print(f"Wave 98 PASS: {len(sources)} pinned blobs and {len(receipts)} CLI replays")

if __name__ == "__main__":
    main()
