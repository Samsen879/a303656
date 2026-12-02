from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent
def read(path):
    return loads((ROOT/path).read_text())

def main():
    for path,h in read("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==h, path
    sources = read("source-map.json")["sources"]
    for s in sources:
        raw = (ROOT/s["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==s["git_blob"], s
    def same(a,b):
        assert (ROOT/a).read_bytes()==(ROOT/b).read_bytes()
    same("sources/pr-1456/baseline.py","sources/pr-1451/replay.py")
    same("sources/pr-1453/verify.py","sources/pr-1400/verify.py")
    assert read("scope.json")["claims"][0]["b401"]["excluded_middle_C"] == "-14901161193841645"
    records = read("receipt-index.json")
    assert {r["id"] for r in records}=={
        "baseline","rational","b401","kummer","density","independent-rational","independent-kummer"
    }
    for r in records:
        assert r["exit_code"]==0 and r["wall_seconds"]>0
        p = run([sys.executable,*r["argv"][1:]],cwd=ROOT/r["cwd"],capture_output=True,check=True)
        for name in ("stdout","stderr"):
            stream=r[name]
            assert sha256((ROOT/stream["path"]).read_bytes()).hexdigest()==stream["sha256"]
            assert sha256(getattr(p,name)).hexdigest()==stream["sha256"], r
    print(f"Wave 102 PASS: {len(sources)} pinned blobs and {len(records)} CLI replays")

if __name__=="__main__":
    main()
