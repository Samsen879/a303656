from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def read(file):
    return loads((ROOT/file).read_text())

def digest(data):
    return sha256(data).hexdigest()

def main():
    parser=ArgumentParser()
    parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    for name,h in read("manifest.json").items():
        assert digest((ROOT/name).read_bytes())==h,name
    pins=read("source-map.json")["sources"]
    for pin in pins:
        raw=(ROOT/pin["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==pin["git_blob"],pin
    jobs=read("receipt-index.json")
    assert {r["id"] for r in jobs}=={"pr-1559","pr-1563","pr-1564","independent"}
    for rec in jobs:
        assert rec["exit_code"]==0 and rec["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            row=rec[stream]
            assert digest((ROOT/row["path"]).read_bytes())==row["sha256"],rec
        if args.full:
            p=run([sys.executable,*rec["argv"][1:]],cwd=ROOT/rec["cwd"],capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(p,stream))==rec[stream]["sha256"],rec
    scope=read("scope.json")
    for pr,rec in scope["results"].items():
        assert {p["head"] for p in pins if str(p["pr"])==pr}=={rec["head"]}
    assert not scope["results"]["1564"]["full_exception_bound"]
    receipt=(ROOT/"receipts/independent.stdout").read_text()
    assert "ORIENTATION g^2 verified for all four gcd associates in three positive controls" in receipt
    assert "H181 25 16759 [1, 1, 3, 65]" in receipt
    assert "PROXY 9581 130760811228023977 25263630439200 20 19418" in receipt
    assert "PASS: 9 integer identities +47 coprime negative blocks" in (ROOT/"receipts/pr-1559.stdout").read_text()
    finite=read("sources/wave117-scope.json")["finite"]
    assert [finite[k] for k in ("strict_overall_ppm","strict_fixed_ppm")]==[
        scope["retained_finite"][k] for k in ("overall_ppm","fixed_mod216_ppm")]
    print(f"Wave 119 PASS: {len(pins)} pinned blobs, {len(jobs)} receipts")

if __name__=="__main__":
    main()
