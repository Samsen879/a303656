from hashlib import sha1, sha256
from pathlib import Path
from json import loads
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def read_json(path):
    return loads((ROOT/path).read_text())

def check():
    for path,digest in read_json("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==digest, path
    for row in read_json("source-map.json")["sources"]:
        raw=(ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    assert (ROOT/"sources/pr-1421/base_plane_verify.py").read_bytes()==(ROOT/"sources/pr-1400/verify.py").read_bytes()
    assert (ROOT/"receipts/pr-1420.stdout").read_bytes()==(ROOT/"receipts/predecessor-compressed.stdout").read_bytes()
    replayed=0
    for record in read_json("receipt-index.json"):
        assert record["exit_code"]==0, record
        for name in ("stdout","stderr"):
            stream=record[name]
            assert sha256((ROOT/stream["path"]).read_bytes()).hexdigest()==stream["sha256"], stream
        argv=list(record["argv"])
        if argv[0]=="python3":
            argv[0]=sys.executable
        result=run(argv,cwd=ROOT/record["cwd"],capture_output=True,check=True)
        for name in ("stdout","stderr"):
            assert sha256(getattr(result,name)).hexdigest()==record[name]["sha256"], record
        replayed+=1
    print(f"Wave 96 PASS: pinned blobs, manifest, five receipt hashes, {replayed} CLI replays")

if __name__=="__main__":
    check()
