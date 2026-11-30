from hashlib import sha1, sha256
from pathlib import Path
from json import loads
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def read_json(path):
    return loads((ROOT/path).read_text())

def check(standard_only=False):
    for path,digest in read_json("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==digest, path
    for row in read_json("source-map.json")["sources"]:
        raw=(ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    assert (ROOT/"sources/pr-1374/root-replay.txt").read_bytes()==(ROOT/"receipts/pr-1374.stdout").read_bytes()
    replayed=0
    for record in read_json("receipt-index.json"):
        assert record["exit_code"]==0, record
        for name in ("stdout","stderr"):
            stream=record[name]
            assert sha256((ROOT/stream["path"]).read_bytes()).hexdigest()==stream["sha256"], stream
        if standard_only and "-S" not in record["argv"]:
            continue
        result=run([sys.executable,*record["argv"][1:]],cwd=ROOT/record["cwd"],capture_output=True,check=True)
        for name in ("stdout","stderr"):
            assert sha256(getattr(result,name)).hexdigest()==record[name]["sha256"], record
        replayed+=1
    print(f"Wave 85 PASS: pinned blobs, manifest, four receipt hashes, {replayed} CLI replays")

if __name__=="__main__":
    check("--standard-only" in sys.argv)
