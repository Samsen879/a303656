from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def read_json(path):
    return loads((ROOT/path).read_text())

def check():
    for path, digest in read_json("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==digest, path
    for entry in read_json("source-map.json")["sources"]:
        raw=(ROOT/entry["local"]).read_bytes()
        blob=sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
        assert blob==entry["git_blob"], entry
    for path in sorted((ROOT/"receipts").glob("*.json")):
        record=loads(path.read_text())
        expected=1 if record["id"]=="independent-first" else 0
        assert record["exit_code"]==expected, record
        for stream in ("stdout","stderr"):
            row=record[stream]
            assert sha256((ROOT/row["path"]).read_bytes()).hexdigest()==row["sha256"], row
        if expected==0:
            argv=[sys.executable,*record["argv"][1:]]
            result=run(argv,cwd=ROOT/record["cwd"],capture_output=True,check=True)
            assert sha256(result.stdout).hexdigest()==record["stdout"]["sha256"], record
            assert sha256(result.stderr).hexdigest()==record["stderr"]["sha256"], record
    print("Wave 79 PASS: pinned blobs, manifest, three successful CLI replays and archived harness-failure hashes")

if __name__=="__main__":
    check()
