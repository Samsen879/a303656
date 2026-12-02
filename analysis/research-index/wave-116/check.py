from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def read(name):
    return loads((ROOT/name).read_text())

def digest(raw):
    return sha256(raw).hexdigest()

def main():
    p=ArgumentParser()
    p.add_argument("--full",action="store_true")
    args=p.parse_args()
    for name,h in read("manifest.json").items():
        assert digest((ROOT/name).read_bytes())==h,name
    sources=read("source-map.json")
    for source in sources:
        blob=(ROOT/source["local"]).read_bytes()
        assert sha1(f"blob {len(blob)}\0".encode()+blob).hexdigest()==source["git_blob"],source
    scope=read("scope.json")
    assert digest((ROOT/"sources/combined.md").read_bytes())==scope["manuscript_sha256"]
    assert digest((ROOT/"sources/combined_replay.py").read_bytes())==scope["replay_sha256"]
    jobs=read("receipt-index.json")
    assert {r["id"] for r in jobs}=={"manuscript","pr-1534","independent"}
    for rec in jobs:
        assert rec["exit_code"]==0 and rec["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            row=rec[stream]
            assert digest((ROOT/row["path"]).read_bytes())==row["sha256"],rec
        if args.full:
            proc=run([sys.executable,*rec["argv"][1:]],cwd=ROOT/rec["cwd"],capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(proc,stream))==rec[stream]["sha256"],rec
    finite=scope["finite"]
    assert int(finite["strict_cap_numerator"])-int(finite["envelope_numerator"])==int(finite["slack_numerator"])
    assert finite["classes"]==[71,179] and not finite["pointwise"]
    assert (ROOT/"receipts/manuscript.stdout").read_text().strip()=="2080 8 4 10 13 29/2 13 361"
    control=(ROOT/"receipts/independent.stdout").read_text().splitlines()
    assert control[0]=="EXACT_BUDGET 996956003/200000000000000000 ceilings and both strict stop margins verified"
    assert [line.split()[1] for line in control[1:]]==["128","51/2","101/3"]
    print(f"Wave 116 PASS: manuscript snapshot, {len(sources)} pinned blobs, {len(jobs)} finite receipts")

if __name__=="__main__":
    main()
