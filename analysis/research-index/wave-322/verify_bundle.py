"""Verify Wave 322 source bytes and proof/finite receipts."""
from ast import literal_eval
from base64 import b64decode
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={"2507":"3f702277185513c023eb7eab32cca9c040d5a4c7",
       "2508":"2e7ee2d2978d25c82f12a9fa9e5a7e09b82481cf",
       "2509":"0f080d6ce18fb7edbc9380570bb4479024c2e6aa"}
STAGES=("guards","tail","low","scalar")


def read(p):
    return (ROOT/p).read_bytes()


def load(p):
    return json.loads(read(p))


def sha(p):
    return sha256(read(p)).hexdigest()


def blob(p):
    b=read(p)
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def rec(p):
    return read(f"receipts/{p}.txt")


def verify_sources():
    manifest=load("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p!=ROOT/"manifest.json" and "__pycache__" not in p.parts
            and ".git" not in p.parts}
    assert actual==set(manifest),(actual-set(manifest),set(manifest)-actual)
    for p,s in manifest.items():
        assert sha(p)==s,p
    meta=load("indices/readback.json")
    assert {str(r["number"]):r["head_sha"] for r in meta[:3]}==HEADS
    assert all(r["base_sha"]==MAIN and r["draft"] for r in meta[:5])
    assert meta[-1]["head_sha"]==HEADS["2509"]
    assert "Correction in progress" in meta[-1]["same_head_notice"]
    rows=load("indices/blobs.json")
    assert len(rows)==12
    for row in rows:
        assert row["ref"]==HEADS[str(row["pr"])]
        assert blob(row["file"])==row["blob"]
        assert sha(row["file"])==row["sha256"]
    for p in HEADS:
        for line in read(f"sources/{p}/SHA256SUMS").decode().splitlines():
            s,f=line.split()
            assert sha(f"sources/{p}/{f}")==s
    pins=load("indices/antecedent-pins.json")
    assert len(pins)==5
    dep=load("index/followup-dependencies-322.json")
    for r in pins:
        assert dep["upstream_pins"][str(r["pr"])]==r["ref"]
        assert blob(r["committed"])==r["blob"]
        b=read(r["committed"])
        assert read(r["file"])==(b if r["encoding"]=="utf-8" else b64decode(b))
        assert sha(r["file"])==r["sha256"]
    for w in (309,321):
        prefix=f"sources/wave-{w}/"
        for p,s in load(prefix+"manifest.json").items():
            if w==309 or (ROOT/(prefix+p)).is_file():
                assert sha(prefix+p)==s,(w,p)
    assert dep["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    assert dep["preceding_local_seal"]=="bf3f20637346b3c24268c7d3ab3deb45b8f364a7"
    for f in ("README.md","LATEST.md"):
        h,s,r=read("sources/wave-321/index/"+f).partition(b"\n\n")
        assert s and r.startswith(b"**Wave 321.**")
        assert read("index/"+f)==h+s+read("index/addendum.md").rstrip()+s+r
    for w in range(314,322):
        f=f"followup-dependencies-{w}.json"
        assert read("index/"+f)==read("sources/wave-321/index/"+f)
    assert sha("sources/wave-314/sources/2478/replay.py")=="af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae"
    for f in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
        assert all(n>=32 or n in (9,10) for n in read(f))
    return len(manifest)


def verify_outputs():
    for pr in (2507,2508):
        assert rec(pr)==read(f"sources/{pr}/ROOT_REPLAY.txt")
    assert b"".join(f"\n=== {s} ===\n".encode()+rec(f"2509-{s}") for s in STAGES)==read("sources/2509/ROOT_REPLAY.txt")
    cert=load("index/certificates.json")
    wave=cert.pop("wave-322")
    assert cert==load("sources/wave-321/index/certificates.json")
    front=load("index/best-onsets.json")
    held=front.pop("audited_held")["1/65536"]
    assert front==load("sources/wave-321/index/best-onsets.json")
    row=wave["windows"]["1/65536"]
    assert row["same_head_release_hold"] and row["math_audit_pass"]
    assert row["onset_exponent"]==2**34 and row["Z"]==19*2**28
    assert (row["H3"],row["H5"],row["terminal"])==(40000,10000,2**32)
    assert row["retained_depths"]==[13,7]
    ind=rec("independent").decode().splitlines()
    assert ind[0].startswith("2507 12 squarefree cases, 25 ")
    assert ind[1].endswith("depth 6/5")
    orig=literal_eval(ind[2].split(" total) ")[-1])
    assert orig==literal_eval(rec("2509-tail").decode().splitlines()[1].split("tail ")[1])
    assert orig[-1]+1==row["h_only_tail_paid"]
    assert int(ind[3].split()[-1])==row["mh_tail_independent_upper"]<row["mh_tail_paid"]
    assert held["safe"]==row["h_only_safe"] and held["physical"]==row["h_only_physical"]
    scan=rec("independent-scan").decode().splitlines()
    assert scan[2].split()==["268435456",str(row["scan_2_28_count"]),"1/65536",*map(str,row["low_signed"])]
    assert scan[3].split()[-1]=="d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a"
    for entry,label in (("2509-scalar","h_only"),("alternate","mh")):
        for moment,line in zip(("safe","physical"),rec(entry).decode().splitlines()[1:]):
            x,y=line.split(" [")
            paid,payment=map(int,x.split()[-2:])
            assert paid==row.get(label+"_tail_paid")
            assert int(y.split()[-1])==row[label+"_"+moment]==cert["frozen_head_ticks"]+payment+2
    assert b"13 priority claims and 56 typed edges" in rec("official-index")


def rerun(job):
    cwd,argv,out=job
    p=subprocess.run([sys.executable,"-IB",*argv],cwd=ROOT/cwd,check=True,capture_output=True)
    assert p.stderr==b"" and p.stdout==rec(out),(argv,p.stderr,p.stdout)
    return out


def main():
    n=verify_sources()
    verify_outputs()
    if "--run" in sys.argv or "--run-fast" in sys.argv:
        jobs=[(".",["independent.py"],"independent"),
              (".",["alternate.py"],"alternate"),
              (".",["sources/index-787/verify_index.py"],"official-index"),
              ("sources/2507",["verify.py"],"2507"),("sources/2508",["verify.py"],"2508")]
        stages=("guards","tail","scalar")
        if "--run" in sys.argv:
            stages=STAGES
            jobs.append((".",["independent_scan.py"],"independent-scan"))
        jobs.extend((".",["sources/2509/replay_low_order.py","sources",s],f"2509-{s}") for s in stages)
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated: "+", ".join(pool.map(rerun,jobs)))
    print("Wave 322 seal verified",n,"files")


if __name__=="__main__":
    main()

