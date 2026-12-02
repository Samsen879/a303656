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
    for path,h in read("manifest.json").items():
        assert digest((ROOT/path).read_bytes())==h,path
    pins=read("source-map.json")["sources"]
    for pin in pins:
        raw=(ROOT/pin["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==pin["git_blob"],pin
    jobs=read("receipt-index.json")
    assert {job["id"] for job in jobs}=={"pr-1568","pr-1570","independent"}
    for rec in jobs:
        assert rec["exit_code"]==0 and rec["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            row=rec[stream]
            assert digest((ROOT/row["path"]).read_bytes())==row["sha256"]
        if args.full:
            p=run([sys.executable,*rec["argv"][1:]],cwd=ROOT/rec["cwd"],capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(p,stream))==rec[stream]["sha256"],rec
    report=(ROOT/"receipts/independent.stdout").read_text().splitlines()
    assert report[1:4]==["SIGNED 181 1","SIGNED -699 -1","OLD_BOX 999999999999999989 9"]
    assert report[-1]=="REFUND [36861865407, 32162731251, 36763307341, 30648521541] 3538261849"
    scope=read("scope.json")
    for pr,r in scope["results"].items():
        assert {pin["head"] for pin in pins if str(pin["pr"])==pr}=={r["head"]}
    finite=read("sources/wave117-scope.json")["finite"]
    assert [finite[k] for k in ("strict_overall_ppm","strict_fixed_ppm")]==[
        scope["retained_finite"][k] for k in ("overall_ppm","fixed_mod216_ppm")]
    print(f"Wave 120 PASS: {len(pins)} pinned blobs, {len(jobs)} receipts")

if __name__=="__main__":
    main()
