from hashlib import sha1, sha256
from pathlib import Path
from json import loads
from subprocess import run
from tempfile import TemporaryDirectory
import sys

ROOT=Path(__file__).resolve().parent

def read_json(path):
    return loads((ROOT/path).read_text())

def check():
    for path,digest in read_json("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==digest, path
    source=read_json("source-map.json")
    for row in source["sources"]:
        raw=(ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    for row in source["local_inputs"]:
        assert sha256((ROOT/row["path"]).read_bytes()).hexdigest()==row["sha256"]
    replayed=0
    with TemporaryDirectory() as directory:
        binary=str(Path(directory)/"lattice")
        for record in read_json("receipt-index.json"):
            archived=record["id"]=="independent-valuation-first"
            assert record["exit_code"]==int(archived), record
            for name in ("stdout","stderr"):
                stream=record[name]
                assert sha256((ROOT/stream["path"]).read_bytes()).hexdigest()==stream["sha256"], stream
            if archived:
                continue
            argv=[binary if x=="build/lattice" else x for x in record["argv"]]
            if argv[0]=="python3":
                argv[0]=sys.executable
            result=run(argv,cwd=ROOT/record["cwd"],capture_output=True,check=True)
            for name in ("stdout","stderr"):
                assert sha256(getattr(result,name)).hexdigest()==record[name]["sha256"], record
            replayed+=1
    print(f"Wave 89 PASS: pinned blobs, manifest, nine receipt hashes, {replayed} CLI replays")

if __name__=="__main__":
    check()
