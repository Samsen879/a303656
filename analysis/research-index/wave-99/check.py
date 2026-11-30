from hashlib import sha1, sha256
from json import loads
from os import environ
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent

def read(path):
    return loads((ROOT/path).read_text())

def main():
    for path,digest in read("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest() == digest, path
    sources = read("source-map.json")["sources"]
    for row in sources:
        raw = (ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    records = read("receipt-index.json")
    env = {**environ,"OPENBLAS_NUM_THREADS":"1"}
    for row in records:
        assert row["exit_code"]==0 and row["wall_seconds"]>0, row
        for name in ("stdout","stderr"):
            stream = row[name]
            assert sha256((ROOT/stream["path"]).read_bytes()).hexdigest()==stream["sha256"]
        if "--full" in sys.argv or row["id"]=="audit-contract":
            result = run([sys.executable,*row["argv"][1:]], cwd=ROOT/row["cwd"],
                         capture_output=True, check=True, env=env)
            for name in ("stdout","stderr"):
                assert sha256(getattr(result,name)).hexdigest()==row[name]["sha256"], row
    assert "new 224883764869477 227576261407869" in (
        ROOT/"receipts/full-1447.stdout").read_text().splitlines()
    print(f"Wave 99 PASS: {len(sources)} pinned blobs, {len(records)} receipts")

if __name__=="__main__":
    main()
