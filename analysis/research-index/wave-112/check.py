import argparse
from concurrent.futures import ThreadPoolExecutor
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

def replay(job):
    proc=run([sys.executable,*job["argv"][1:]],cwd=ROOT/job["cwd"],
             env={**environ,"OPENBLAS_NUM_THREADS":"1"},
             capture_output=True,check=True)
    for stream in ("stdout","stderr"):
        assert digest(getattr(proc,stream))==job[stream]["sha256"],job

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    for path,h in load("manifest.json").items():
        assert digest((ROOT/path).read_bytes())==h,path
    sources=load("source-map.json")["sources"]
    for src in sources:
        raw=(ROOT/src["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==src["git_blob"],src
    receipts=load("receipt-index.json")
    assert {job["id"] for job in receipts}=={
        "pr-1520","pr-1519","pr-1249","independent","height-independent","pinned-slices"}
    for job in receipts:
        assert job["exit_code"]==0 and job["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            rec=job[stream]
            raw=(ROOT/rec["path"]).read_bytes()
            assert digest(raw)==rec["sha256"],job
            if stream=="stdout" and job["id"]=="pr-1520":
                prefix=b"hist 265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0\n"
                assert raw==prefix+(ROOT/"sources/pr-1520/replay_log.txt").read_bytes()

    scope=load("scope.json")
    best=scope["global_best"]
    described=scope["cohorts"]
    oldfile=described["prior"]["ledger"]
    assert digest((ROOT/oldfile).read_bytes())==described["prior"]["ledger_sha256"]
    old=load(oldfile)
    new=load("slice-totals.json")
    assert [r["slice"] for r in new]==[r["slice"] for r in old]==list(range(216))
    independent=(ROOT/"receipts/independent.stdout").read_text().splitlines()
    pinned=(ROOT/"receipts/pinned-slices.stdout").read_text().splitlines()
    assert [x for x in independent if x.startswith("SLICE ")]==pinned[1::2]
    oldkeys=("old","gain","gain_upper","updated","new")
    newkeys=("prior","active_gain","active_gain_upper","active_updated","new","combined_updated")
    M=3220063
    for r,(oldrow,row) in enumerate(zip(old,new,strict=True)):
        assert pinned[2*r].split()==["PRIOR",str(r),*(str(oldrow[key]) for key in oldkeys)]
        assert pinned[2*r+1].split()==["SLICE",str(r),*(str(row[key]) for key in newkeys)]
        prev,gain,room,count,updated,combined=(int(row[key]) for key in newkeys)
        assert prev==int(oldrow["new"]) and updated==prev-gain and 0<gain<=room
        assert 10*gain>=9*room and count>0 and combined==oldrow["updated"]+count<=M
    sums=[sum(int(row[k]) for row in new) for k in newkeys]
    active=described["active"]
    assert sums==[int(described["prior"]["total"]),int(active["gain"]),int(active["possible_gain"]),
                  active["updated"],int(described["final_sum"]),described["combined_updated"]]
    peak=max(int(row["new"]) for row in new)
    assert peak==int(described["final_max"])
    assert [r["slice"] for r in new if int(r["new"])==peak]==best["worst_classes"]
    assert ceil(Fraction(sums[4],216*100*M))==int(best["overall_numerator"])
    assert ceil(Fraction(peak,100*M))==int(best["fixed_mod216_numerator"])
    assert f"SIGNATURES {active['scored']} {active['accepted']}" in independent
    assert "budgets [7186, 110451] [5756, 103692]" in (ROOT/"receipts/pr-1520.stdout").read_text()
    height=(ROOT/"receipts/height-independent.stdout").read_text()
    assert "E73 18139081 17108403" in height
    assert "NATIVE 342250 322124502121" in height
    if args.full:
        with ThreadPoolExecutor(max_workers=2) as workers:
            tuple(workers.map(replay, receipts))
    print(f"Wave 112 PASS: {len(sources)} pinned blobs, {len(receipts)} receipts, {len(new)} exact slice updates")

if __name__=="__main__":
    main()
