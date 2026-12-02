from argparse import ArgumentParser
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
    parser=ArgumentParser()
    parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    for path,expected in read("manifest.json").items():
        assert digest((ROOT/path).read_bytes())==expected,path
    sources=read("source-map.json")
    for item in sources:
        data=(ROOT/item["local"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==item["git_blob"],item
    scope=read("scope.json")
    for filename,key in (("proof.md","manuscript_sha256"),("replay.py","manuscript_replay_sha256")):
        assert digest((ROOT/"sources"/filename).read_bytes())==scope[key]
    jobs=read("receipt-index.json")
    assert {r["id"] for r in jobs}=={"manuscript-finite","independent-controls"}
    for job in jobs:
        assert job["exit_code"]==0 and job["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            row=job[stream]
            assert digest((ROOT/row["path"]).read_bytes())==row["sha256"],job
        if args.full:
            proc=run([sys.executable,*job["argv"][1:]],cwd=ROOT/job["cwd"],capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(proc,stream))==job[stream]["sha256"],job
    old=(ROOT/"receipts/manuscript-finite.stdout").read_text()
    new=(ROOT/"receipts/independent-controls.stdout").read_text()
    assert "native raw 22 522741 85317 437424" in old
    assert "exact dyadic recurrence controls 896" in new
    assert not scope["finite_controls"]["analytic_validation"]
    assert not scope["raw_bound"]["numeric_X0_certified"]
    print(f"Wave 115 PASS: manuscript snapshot, {len(sources)} pinned inputs, {len(jobs)} finite receipts")

if __name__=="__main__":
    main()
