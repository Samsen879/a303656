from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def read(name):
    return loads((ROOT/name).read_text())

def digest(data):
    return sha256(data).hexdigest()

def main():
    p=ArgumentParser()
    p.add_argument("--full",action="store_true")
    args=p.parse_args()
    for file,expected in read("manifest.json").items():
        assert digest((ROOT/file).read_bytes())==expected,file
    inputs=read("source-map.json")
    for src in inputs:
        raw=(ROOT/src["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==src["git_blob"],src
    scope=read("scope.json")
    for name,h in scope["staged_sha256"].items():
        assert digest((ROOT/"sources"/name).read_bytes())==h
    jobs=read("receipt-index.json")
    assert {x["id"] for x in jobs}=={"manuscript","independent"}
    for rec in jobs:
        assert rec["exit_code"]==0 and rec["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            row=rec[stream]
            assert digest((ROOT/row["path"]).read_bytes())==row["sha256"],rec
        if args.full:
            result=run([sys.executable,*rec["argv"][1:]],cwd=ROOT/rec["cwd"],capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(result,stream))==rec[stream]["sha256"],rec
    old=read("sources/pr-1529/audited-slices.json")
    assert len(old)==216 and all(v["addresses"]==3220063 for v in old)
    nums=[int(v["score"]) for v in old]
    avg=Fraction(sum(nums),216*3220063*10**15)
    cap=Fraction(max(nums),3220063*10**15)
    g=Fraction(1,10**9)
    assert avg+3*g<Fraction(22421,10**8) and cap+2*g<Fraction(22689,10**8)
    receipt=(ROOT/"receipts/independent.stdout").read_text()
    assert "REAL_WINDOW 10585/2 5293 25 24/49" in receipt
    assert "NONPREFIX 133" in receipt and "SUPPORT 1913" in receipt
    print(f"Wave 117 PASS: staged snapshot, {len(inputs)} pinned blobs, {len(jobs)} finite receipts, {len(old)} exact slices")

if __name__=="__main__":
    main()
