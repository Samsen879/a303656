from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent
def read(path):
    return loads((ROOT/path).read_text())

def main():
    for path,h in read("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==h, path
    sources=read("source-map.json")["sources"]
    for row in sources:
        raw=(ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    records=read("receipt-index.json")
    assert {r["id"] for r in records}=={"pr-1458","pr-1461","pr-1467","independent"}
    for row in records:
        assert row["exit_code"]==0 and row["wall_seconds"]>0
        rerun="--full" in sys.argv or row["id"]!="independent"
        if rerun:
            p=run([sys.executable,*row["argv"][1:]],cwd=ROOT/row["cwd"],
                  capture_output=True,check=True)
        for stream in ("stdout","stderr"):
            entry=row[stream]
            assert sha256((ROOT/entry["path"]).read_bytes()).hexdigest()==entry["sha256"], row
            if rerun:
                assert sha256(getattr(p,stream)).hexdigest()==entry["sha256"], row
    print(f"Wave 104 PASS: {len(sources)} pinned blobs and {len(records)} receipts")

if __name__=="__main__":
    main()
