from fractions import Fraction
from hashlib import sha1, sha256
from json import loads
from math import ceil
from os import environ
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent
def read(path):
    return loads((ROOT/path).read_text())

def main():
    for f,h in read("manifest.json").items():
        assert sha256((ROOT/f).read_bytes()).hexdigest()==h, f
    sources=read("source-map.json")["sources"]
    for s in sources:
        raw=(ROOT/s["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==s["git_blob"], s
    records=read("receipt-index.json")
    assert {r["id"] for r in records}=={
        "pr-1464","pr-1465","independent-aggregation","independent-five"
    }
    for row in records:
        assert row["exit_code"]==0 and row["wall_seconds"]>0
        rerun="--full" in sys.argv or row["id"] in {"pr-1465","independent-five"}
        if rerun:
            p=run([sys.executable,*row["argv"][1:]],cwd=ROOT/row["cwd"],capture_output=True,
                  check=True,env={**environ,"OPENBLAS_NUM_THREADS":"1"})
        for stream in ("stdout","stderr"):
            s=row[stream]
            assert sha256((ROOT/s["path"]).read_bytes()).hexdigest()==s["sha256"], row
            if rerun:
                assert sha256(getattr(p,stream)).hexdigest()==s["sha256"], row
    base=read("baseline-1454-slices.json")
    rows=read("slice-totals.json")
    assert [r["slice"] for r in rows]==list(range(216))
    assert [r["old"] for r in rows]==[r["new"] for r in base]
    assert all(int(r["old"])-int(r["new"])==int(r["correction"])>=0 for r in rows)
    d=[int(r["correction"]) for r in rows]
    assert sum(t>0 for t in d)==159 and sum(d)==13513706914306
    q=[int(r["new"]) for r in rows]
    assert [i for i,x in enumerate(q) if x==max(q)]==[35,143]
    assert (sum(q),max(q))==(15641421317531544207558399,73280987802786772131906)
    assert (ceil(Fraction(sum(q),216*100*3220063)),ceil(Fraction(max(q),100*3220063)))==(
        224883760290295,227576254883171)
    print(f"Wave 103 PASS: {len(sources)} pinned blobs, {len(records)} receipts and {len(rows)} exact slices")

if __name__=="__main__":
    main()
