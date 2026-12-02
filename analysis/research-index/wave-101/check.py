from fractions import Fraction
from hashlib import sha1, sha256
from json import loads
from math import ceil
from os import environ
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent
def load(path):
    return loads((ROOT/path).read_text())

def main():
    for name,h in load("manifest.json").items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==h, name
    sources = load("source-map.json")["sources"]
    for s in sources:
        raw = (ROOT/s["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==s["git_blob"], s
    assert (ROOT/"sources/pr-1455/verify.py").read_bytes()==(
        ROOT/"sources/pr-1448/verify.py").read_bytes()
    records = load("receipt-index.json")
    assert {r["id"] for r in records}=={
        "pr-1454","independent-aggregation","pr-1455","independent-four"
    }
    for r in records:
        assert r["exit_code"]==0 and r["wall_seconds"]>0
        do_run = "--full" in sys.argv or r["id"] in {"pr-1455","independent-four"}
        if do_run:
            result=run([sys.executable,*r["argv"][1:]],cwd=ROOT/r["cwd"],
                       capture_output=True, check=True,
                       env={**environ,"OPENBLAS_NUM_THREADS":"1"})
        for name in ("stdout","stderr"):
            stream=r[name]
            assert sha256((ROOT/stream["path"]).read_bytes()).hexdigest()==stream["sha256"]
            if do_run:
                assert sha256(getattr(result,name)).hexdigest()==stream["sha256"], r
    old_rows=load("baseline-1447-slices.json")
    rows=load("slice-totals.json")
    assert [r["slice"] for r in rows]==list(range(216))
    fresh=[]
    ds=[]
    for r,o in zip(rows,old_rows):
        prev,n,d=map(int,(r["old"],r["new"],r["correction"]))
        assert prev==int(o["new"]) and prev-n==d>=0
        fresh.append(n)
        ds.append(d)
    assert sum(d>0 for d in ds)==159 and sum(ds)==318483976772193280
    total,largest=sum(fresh),max(fresh)
    assert [r for r,n in enumerate(fresh) if n==largest]==[35,143]
    assert (ceil(Fraction(total,216*3220063*100)),ceil(Fraction(largest,3220063*100)))==(
        224883760290489,227576254883743)
    print(f"Wave 101 PASS: {len(sources)} pinned blobs, {len(records)} receipts and {len(rows)} exact slices")

if __name__=="__main__":
    main()
