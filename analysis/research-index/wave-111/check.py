import argparse
from fractions import Fraction
from hashlib import sha1, sha256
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
    args=parser.parse_args()
    for path,h in load("manifest.json").items():
        assert digest((ROOT/path).read_bytes())==h,path
    sources=load("source-map.json")["sources"]
    for src in sources:
        raw=(ROOT/src["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==src["git_blob"],src
    receipts=load("receipt-index.json")
    assert {job["id"] for job in receipts}=={"pr-1513","pr-1512","independent","pinned-slices"}
    for job in receipts:
        assert job["exit_code"]==0 and job["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            rec=job[stream]
            raw=(ROOT/rec["path"]).read_bytes()
            assert digest(raw)==rec["sha256"],job
            if stream=="stdout" and job["id"] in {"pr-1513","pr-1512"}:
                assert raw==(ROOT/"sources"/job["id"]/"replay_log.txt").read_bytes()
        if args.full:
            proc=run([sys.executable,*job["argv"][1:]],cwd=ROOT/job["cwd"],
                     env={**environ,"OPENBLAS_NUM_THREADS":"1"},
                     capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(proc,stream))==job[stream]["sha256"],job

    scope=load("scope.json")
    cohort=scope["cohort"]
    best=scope["global_best"]
    audited=scope["control_120"]
    rows=load("slice-totals.json")
    assert [row["slice"] for row in rows]==list(range(216))
    raw=(ROOT/"receipts/independent.stdout").read_text().splitlines()
    slices=[line for line in raw if line.startswith("SLICE ")]
    assert slices==(ROOT/"receipts/pinned-slices.stdout").read_text().splitlines()
    keys=("old","gain","gain_upper","updated","new")
    M=cohort["seed_addresses_per_slice"]
    assert [str(row["slice"]) for row in rows]==[line.split()[1] for line in slices]
    for line,row in zip(slices,rows,strict=True):
        assert line.split()[2:]==[str(row[k]) for k in keys]
        old,gain,room,count,new=(int(row[key]) for key in keys)
        assert old-gain==new and 0<gain<=room and 10*gain>=9*room and 0<count<=M
    prev_path=ROOT/"../wave-108/slice-totals.json"
    if prev_path.is_file():
        old_rows=loads(prev_path.read_text())
        assert [r["old"] for r in rows]==[r["pair"] for r in old_rows]
    totals={key:sum(int(r[key]) for r in rows) for key in keys}
    assert list(totals.values())==[int(cohort[key]) for key in
                                 ("old_sum","gain","gain_upper","updated_occurrences","new_sum")]
    maximum=max(int(r["new"]) for r in rows)
    assert maximum==int(cohort["new_max"])
    assert [r["slice"] for r in rows if int(r["new"])==maximum]==best["worst_classes"]
    assert ceil(Fraction(maximum,100*M))==int(best["fixed_mod216_numerator"])
    assert ceil(Fraction(totals["new"],100*M*len(rows)))==int(best["overall_numerator"])
    assert cohort["histogram_sha256"] in raw[1]
    assert f"SIGNATURES {cohort['scored']} {cohort['passed']}" in raw
    assert raw[-1].split()==["CONTROL120",
                             *(audited[k] for k in ("gain_two","gain_three","gain_seven","gain_upper")),
                             *map(str,audited["visits"]),audited["min_fraction"]]
    print(f"Wave 111 PASS: {len(sources)} pinned blobs, {len(receipts)} receipts, {len(rows)} exact slice updates")

if __name__=="__main__":
    main()
