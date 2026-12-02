from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent

def read(path):
    return loads((ROOT / path).read_text())

def main():
    for path,digest in read("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==digest, path
    sources = read("source-map.json")["sources"]
    for row in sources:
        raw = (ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    records = read("receipt-index.json")
    assert {r["id"] for r in records} == {"independent-gaussian","independent-pell","pr-1450","pr-1451"}
    for row in records:
        assert row["exit_code"]==0 and row["wall_seconds"]>0
        result = run([sys.executable,*row["argv"][1:]],cwd=ROOT/row["cwd"],
                     capture_output=True,check=True)
        for name in ("stdout","stderr"):
            stream=row[name]
            assert sha256((ROOT/stream["path"]).read_bytes()).hexdigest()==stream["sha256"], row
            assert sha256(getattr(result,name)).hexdigest()==stream["sha256"], row
    rows=read("depth7.json")
    assert [len(x["groups"]) for x in rows]==[2,2]
    print(f"Wave 100 PASS: {len(sources)} pinned blobs, {len(records)} complete CLI replays")

if __name__=="__main__":
    main()
