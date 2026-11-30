from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent
def read(name):
    return loads((ROOT/name).read_text())

def main():
    for path,h in read("manifest.json").items():
        assert sha256((ROOT/path).read_bytes()).hexdigest()==h, path
    src=read("source-map.json")["sources"]
    for r in src:
        b=(ROOT/r["local"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==r["git_blob"], r
    records=read("receipt-index.json")
    assert {r["id"] for r in records}=={"pr-1474","pr-1475","independent","instrumented"}
    for r in records:
        assert r["exit_code"]==0 and r["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            rec=r[stream]
            assert sha256((ROOT/rec["path"]).read_bytes()).hexdigest()==rec["sha256"], r
        if r["id"]=="independent" or "--full" in sys.argv:
            p=run([sys.executable,*r["argv"][1:]],cwd=ROOT/r["cwd"],capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert sha256(getattr(p,stream)).hexdigest()==r[stream]["sha256"], r
    raw,signed=read("scope.json")["claims"]
    assert raw["raw_with_diagnostic"][1]-raw["raw_without_diagnostic"][1]==6454
    assert raw["raw_with_diagnostic"][2]-raw["raw_without_diagnostic"][2]==5098
    assert raw["raw_without_diagnostic"][3]==2*raw["raw_without_diagnostic"][2]
    assert signed["signed_original"][-1]==signed["signed_reverse"][-1]==3196
    assert signed["signed_original"][1]<signed["multiplicity_expanded_signed_reads"]<raw["raw_without_diagnostic"][2]
    print(f"Wave 106 PASS: {len(src)} pinned blobs and {len(records)} receipts")

if __name__=="__main__":
    main()
