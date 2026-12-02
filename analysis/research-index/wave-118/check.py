from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def read(p):
    return loads((ROOT/p).read_text())

def digest(raw):
    return sha256(raw).hexdigest()

def main():
    parser=ArgumentParser()
    parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    for file,h in read("manifest.json").items():
        assert digest((ROOT/file).read_bytes())==h,file
    pins=read("source-map.json")
    for pin in pins:
        raw=(ROOT/pin["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==pin["git_blob"],pin
    jobs=read("receipt-index.json")
    assert {r["id"] for r in jobs}=={"pr-1550","pr-1552","pr-1556","pr-1557","pr-1549","independent"}
    for rec in jobs:
        assert rec["exit_code"]==0 and rec["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            meta=rec[stream]
            assert digest((ROOT/meta["path"]).read_bytes())==meta["sha256"],rec
        if args.full:
            proc=run([sys.executable,*rec["argv"][1:]],cwd=ROOT/rec["cwd"],capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(proc,stream))==rec[stream]["sha256"],rec
    lines=(ROOT/"receipts/independent.stdout").read_text().splitlines()
    assert lines[:4]==["FIELD 2 8 19","FIELD 5 10 17",
                         "DYADIC lifted through 128 on both places","AUX 17 53 3796 2928 2"]
    assert lines[-1]=="FANO literal split valuations 49 odd inert 86975743 1 external odd support >= 24"
    assert "332398 actual inert-prime controls" in (ROOT/"receipts/pr-1549.stdout").read_text()
    scope=read("scope.json")
    assert scope["rank7"]["status"]=="UNKNOWN" and not scope["rank7"]["global_point"]
    finite=read("sources/wave117-scope.json")["finite"]
    assert [finite[k] for k in ("strict_overall_ppm","strict_fixed_ppm")]==[
        scope["retained_finite"][k] for k in ("overall_ppm","fixed_mod216_ppm")]
    print(f"Wave 118 PASS: {len(pins)} pinned blobs, {len(jobs)} receipts, literal Rank-7 and Fano controls")

if __name__=="__main__":
    main()
