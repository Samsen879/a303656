from hashlib import sha1,sha256
from json import loads
from math import comb
from os import environ
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent
def read(name):
    return loads((ROOT/name).read_text())

def main():
    for name,h in read("manifest.json").items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==h, name
    src=read("source-map.json")["sources"]
    for row in src:
        raw=(ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    assert (ROOT/"sources/pr-1463/verify.py").read_bytes()==(ROOT/"sources/pr-1400/verify.py").read_bytes()
    for file,pr in (("moments.py",1463),("verify.py",1463),("components.py",1466),
                    ("cover.py",1471),("fourth.py",1471)):
        assert (ROOT/"stack"/file).read_bytes()==(ROOT/f"sources/pr-{pr}"/file).read_bytes()
    records=read("receipt-index.json")
    assert {r["id"] for r in records}=={"cover","fourth","independent"}
    for row in records:
        assert row["exit_code"]==0 and row["wall_seconds"]>0
        if "--full" in sys.argv:
            p=run([sys.executable,*row["argv"][1:]],cwd=ROOT/row["cwd"],
                  capture_output=True,check=True,env={**environ,"OPENBLAS_NUM_THREADS":"1"})
        for stream in ("stdout","stderr"):
            s=row[stream]
            assert sha256((ROOT/s["path"]).read_bytes()).hexdigest()==s["sha256"], row
            if "--full" in sys.argv:
                assert sha256(getattr(p,stream)).hexdigest()==s["sha256"], row
    a=read("window-ledger.json")
    h=a["histogram"]
    assert sum(h)==10**12 and sum(h[1:])==119394004187 and len(h)==9 and h[-1]==1
    assert [sum(n*comb(t,j) for t,n in enumerate(h)) for j in range(1,5)]==[
        126540713949,7408503009,268463815,6797767]
    assert sum(h[t]*comb(t-1,3) for t in range(4,9))==6670568
    assert all(e==1 and 0<digit<p*p and digit%p==0 for p,e,digit in a["witness"])
    print(f"Wave 105 PASS: {len(src)} pinned blobs, {len(records)} receipts, union {sum(h[1:])}")

if __name__=="__main__":
    main()
