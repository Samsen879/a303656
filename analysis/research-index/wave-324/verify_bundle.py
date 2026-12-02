"""Verify the exact Wave 324 source, independent checks, and archive receipts."""
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from hashlib import sha1,sha256
from math import isqrt
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={"2514":"71f5c9051912e39cefdfbf152922a9ce47a0da98",
       "2515":"c68edd0d39e43f2674e7620a0c38e3e96b2e2e7e",
       "2516":"2c29fae0a17b53d3c19eb76e68eba39b643f6395"}
STAGES=("guards","tail","low","scalar")


def rd(p):
    return (ROOT/p).read_bytes()


def data(p):
    return json.loads(rd(p))


def rec(p):
    return rd(f"receipts/{p}.txt")


def sha(p):
    return sha256(rd(p)).hexdigest()


def blob(p):
    b=rd(p)
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def run(job):
    cwd,argv,out=job
    r=subprocess.run([sys.executable,"-IB",*argv],cwd=ROOT/cwd,check=True,capture_output=True)
    assert r.stderr==b"" and r.stdout==rec(out),(argv,r.stderr,r.stdout)
    return out


def main():
    M=data("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p!=ROOT/"manifest.json" and ".git" not in p.parts
            and "__pycache__" not in p.parts}
    assert set(M)==actual,(set(M)-actual,actual-set(M))
    assert all(sha(p)==s for p,s in M.items())
    meta=data("indices/readback.json")
    assert all(r["base_sha"]==MAIN and r["draft"] for r in meta)
    assert {str(r["number"]):r["head_sha"] for r in meta[:3]}==HEADS
    ps=data("indices/blobs.json")
    assert len(ps)==12
    for p in ps:
        assert p["ref"]==HEADS[str(p["pr"])]
        assert blob(p["file"])==p["blob"] and sha(p["file"])==p["sha256"]
    dep=data("index/followup-dependencies-324.json")
    assert dep["main"]==MAIN and dep["heads"]==HEADS
    assert dep["preceding_local_seal"]=="9a2f8e8397f2aac714dc8e70a78ab06e8bdab325"
    ap=data("indices/antecedent-pins.json")
    assert len(ap)==2
    for p in ap:
        assert p["ref"]==dep["upstream_pins"][str(p["pr"])]
        assert blob(p["file"])==p["blob"] and sha(p["file"])==p["sha256"]
    for pr in HEADS:
        for line in rd(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            sha0,n=line.split()
            assert sha(f"sources/{pr}/{n}")==sha0
    for n in (309,323):
        folder=f"sources/wave-{n}/"
        for p,s in data(folder+"manifest.json").items():
            if n==309 or (ROOT/folder/p).is_file():
                assert sha(folder+p)==s,(n,p)
    assert sha("sources/wave-314/sources/2478/replay.py")=="af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae"
    for w in range(314,324):
        f=f"followup-dependencies-{w}.json"
        assert rd("index/"+f)==rd("sources/wave-323/index/"+f)
    for f in ("README.md","LATEST.md"):
        h,sep,rest=rd("sources/wave-323/index/"+f).partition(b"\n\n")
        assert sep and rest.startswith(b"**Wave 323.**")
        assert rd("index/"+f)==h+sep+rd("index/addendum.md").rstrip()+sep+rest
    for p in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
        assert all(i>=32 or i in (9,10) for i in rd(p)),p
    cert=data("index/certificates.json")
    wave=cert.pop("wave-324")
    assert cert==data("sources/wave-323/index/certificates.json")
    assert wave["integer_denominator"]=="floor(2X)-floor(X)"
    assert wave["heads"]==HEADS and wave["fricke"]["all_top"]=="UNKNOWN"
    assert not wave["fricke"]["actual_cover_LCM_evaluated"]
    cur=data("index/best-onsets.json")
    ind=rec("independent").decode().splitlines()
    scan=rec("independent-scan").decode().splitlines()
    assert "1913 lift records" in ind[0]
    assert scan[1].endswith("93eb1e754a4f871a0a063990fe94a054da2c4ec6bb21f0834167080b324573ff")
    assert scan[-1].endswith("5b873bd1f2b8f97f0db811630a2fe508856dfb7a15f93a90e162fbc78ed1e694")
    for L,row in wave["whole_window"].items():
        n=str(row["pr"])
        root=b"".join(f"\n=== {s} ===\n".encode()+rec(f"{n}-{s}") for s in STAGES)
        assert root==rd(f"sources/{n}/ROOT_REPLAY.txt"),n
        assert cur["targeted"][L]=={k:row[k] for k in ("pr","safe","physical")}|{"frontier":True}
        assert isqrt(2**row["band_last"])==row["support_end"]==row["Z"]
        assert row["onset_exponent"]==F(L)*2**50
        assert rec(f"{n}-guards").decode().splitlines()[-1].endswith(f"{L} {row['slack']}")
        assert f"direct low {L} {tuple(row['low_signed'])}" in rec(f"{n}-low").decode()
        assert f"{row['Z']} {row['direct_counts']} {L} {' '.join(map(str,row['low_signed']))}" in scan
        tail=literal_eval(rec(f"{n}-tail").decode().splitlines()[-1].split("tail ")[1])
        assert tail[-1]+1==row["paid_tail"]
        assert any(f"{tail} Z/mod-4 switch" in line for line in ind)
        for col,line in zip(("safe","physical"),rec(f"{n}-scalar").decode().splitlines()[1:]):
            left,right=line.split(" [")
            paid,payment=map(int,left.split()[-2:])
            assert paid==row["paid_tail"]
            assert int(right.split()[-1])==row[col]==cert["frozen_head_ticks"]+payment+2
        del cur["targeted"][L]
    assert cur==data("sources/wave-323/index/best-onsets.json")
    assert rec("2515")==rd("sources/2515/ROOT_REPLAY.txt")
    assert ind[-1].endswith("adjacent unit, 408116 bits")
    assert dep["priority_prs"]==data("sources/index-787/audit.json")["priority_prs"]
    assert b"13 priority claims and 56 typed edges" in rec("official-index")
    if "--run" in sys.argv or "--run-fast" in sys.argv:
        jobs=[(".",["independent.py"],"independent"),
              ("sources/2515",["verify.py"],"2515"),
              (".",["sources/index-787/verify_index.py"],"official-index")]
        stages=("guards","tail","scalar")
        if "--run" in sys.argv:
            stages=STAGES
            jobs.append((".",["independent_scan.py"],"independent-scan"))
        jobs.extend((".",[f"sources/{n}/replay_L{l}.py","sources",s],f"{n}-{s}")
                    for n,l in ((2514,19),(2516,20)) for s in stages)
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated: "+", ".join(pool.map(run,jobs)))
    print("Wave 324 seal verified",len(M),"files")


if __name__=="__main__":
    main()

