import argparse
from fractions import Fraction
from hashlib import sha1,sha256
from json import loads
from math import ceil
from os import environ
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def load(name):
    return loads((ROOT/name).read_text())

def digest(data):
    return sha256(data).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    options=parser.parse_args()
    for path,h in load("manifest.json").items():
        assert digest((ROOT/path).read_bytes())==h,path
    pins=load("source-map.json")["sources"]
    for entry in pins:
        data=(ROOT/entry["local"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==entry["git_blob"],entry
    receipts=load("receipt-index.json")
    assert {entry["id"] for entry in receipts}=={
        "pinned","independent","selector","pr-1524","pr-1249"}
    for rec in receipts:
        assert rec["exit_code"]==0 and rec["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            stream_meta=rec[stream]
            assert digest((ROOT/stream_meta["path"]).read_bytes())==stream_meta["sha256"],rec
        if options.full:
            result=run([sys.executable,*rec["argv"][1:]],cwd=ROOT/rec["cwd"],
                       env={**environ,"OPENBLAS_NUM_THREADS":"1"},capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(result,stream))==rec[stream]["sha256"],rec

    scope=load("scope.json")
    best=scope["best"]
    proof=scope["verification"]
    hist="hist "+proof["histogram_sha256"]+"\n"
    pinned=(ROOT/"receipts/pinned.stdout").read_text()
    published=(ROOT/"sources/pr-1529/replay_log.txt").read_text()
    assert pinned.startswith(hist+published)
    pinned_rows=pinned[len(hist+published):].splitlines()
    independent=(ROOT/"receipts/independent.stdout").read_text().splitlines()
    winner=(ROOT/"receipts/selector.stdout").read_text().strip()
    assert winner=="WINNERS "+proof["full_winner_sha256"] and winner in independent
    exact=[line for line in independent if line.startswith("SLICE ")]
    assert exact==pinned_rows
    p=proof["precision"]
    assert "PRECISION "+" ".join(str(p[k]) for k in ("profiles","rational_controls","fallbacks",
                                                    "binary64_above_extended")) in independent
    rows=load("slice-totals.json")
    assert [r["slice"] for r in rows]==list(range(216))
    for row,entry in zip(rows,exact,strict=True):
        assert entry=="SLICE "+" ".join(str(row[k]) for k in ("slice","addresses","score"))
    M=proof["physical_per_slice"]
    assert all(r["addresses"]==M for r in rows)
    assert sum(r["addresses"] for r in rows)==proof["physical_occurrences"]
    total=sum(int(r["score"]) for r in rows)
    maximum=max(int(r["score"]) for r in rows)
    assert (total,maximum)==(int(best["score_total"]),int(best["score_maximum"]))
    assert [r["slice"] for r in rows if int(r["score"])==maximum]==best["worst_classes"]
    assert ceil(Fraction(1000*total,216*M))==int(best["overall_numerator"])
    assert ceil(Fraction(1000*maximum,M))==int(best["fixed_mod216_numerator"])
    print(f"Wave 113 PASS: {len(pins)} pinned blobs, {len(receipts)} receipts, {len(rows)} exact slices")

if __name__=="__main__":
    main()
