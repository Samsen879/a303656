from fractions import Fraction as F
from hashlib import sha1,sha256
from json import loads
from math import ceil
from os import environ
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
    receipts=read("receipt-index.json")
    assert {r["id"] for r in receipts}=={"pr-1482","pr-1484","baseline-contract","independent"}
    assert all(r["exit_code"]==0 and r["wall_seconds"]>0 for r in receipts)
    for row in receipts:
        for stream in ("stdout","stderr"):
            rec=row[stream]
            assert sha256((ROOT/rec["path"]).read_bytes()).hexdigest()==rec["sha256"], row
        if "--full" in sys.argv:
            p=run([sys.executable,*row["argv"][1:]],cwd=ROOT/row["cwd"],
                  capture_output=True,check=True,env={**environ,"OPENBLAS_NUM_THREADS":"1"})
            for stream in ("stdout","stderr"):
                assert sha256(getattr(p,stream)).hexdigest()==row[stream]["sha256"],row
    rows=read("slice-totals.json")
    old=read("inputs/slice-totals.json")
    assert [r["slice"] for r in rows]==list(range(216))
    for r,b in zip(rows,old):
        baseline=int(r["baseline"])
        assert baseline==int(b["new"])
        assert baseline-int(r["paid271"])==int(r["paid271_deduction"])>0
        assert baseline-int(r["paid379"])==140242370937272688546
    for name,exp in (("paid271",(224883759935741,227576254529890)),
                     ("paid379",(224448233498001,227140728090878))):
        vals=[int(r[name]) for r in rows]
        assert [i for i,v in enumerate(vals) if v==max(vals)]==[35,143]
        assert (ceil(F(sum(vals),216*100*3220063)),ceil(F(max(vals),100*3220063)))==exp
    print(f"Wave 107 PASS: {len(src)} pinned blobs, {len(receipts)} receipts, {len(rows)} verified slices")

if __name__=="__main__":
    main()
