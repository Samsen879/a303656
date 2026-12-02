"""Verify fixed Wave 325 bytes, receipts, and optional portable replays."""
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
RELEASE="0a9d8640f49c035fb106c7fbc079941eed287286"
HEADS={"2519":"89619c6ec9d5c84193bcf66fdb7f328b1ce90a54",
       "2521":"f66263a4b7ee8ac8e23f636e8d57935fe1df19e4",
       "2520":"c07c337a7855367c1498ff94daa45a764426cda3"}


def rd(p):
    return (ROOT/p).read_bytes()


def load(p):
    return json.loads(rd(p))


def sha(p):
    return sha256(rd(p)).hexdigest()


def blob(p):
    b=rd(p)
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def rec(p):
    return rd(f"receipts/{p}.txt")


def run(job):
    cwd,args,out=job
    q=subprocess.run([sys.executable,"-IB",*args],cwd=ROOT/cwd,check=True,capture_output=True)
    assert not q.stderr,(args,q.stderr)
    exp=rec(out)
    if "--run-fast" in sys.argv and "--run" not in sys.argv and out.startswith("2519-"):
        # Scalar-only execution emits the coefficients, then physical setup and cap rows.
        exp=b"".join(x+b"\n" for x in exp.splitlines()
                     if x.startswith((b"single mass",b"order mass",b"mass lower",
                                      b"panel ",b"caps_")))
    assert q.stdout==exp,(args,q.stdout)
    return out


def verify():
    M=load("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p!=ROOT/"manifest.json" and ".git" not in p.parts
            and "__pycache__" not in p.parts}
    assert set(M)==actual,(set(M)-actual,actual-set(M))
    for p,s in M.items():
        assert sha(p)==s,p
    meta=load("indices/readback.json")
    assert all(r["base_sha"]==MAIN and r["draft"] for r in meta)
    assert {str(r["number"]):r["head_sha"] for r in meta[:3]}==HEADS
    assert (meta[-1]["number"],meta[-1]["head_sha"])==(787,RELEASE)
    ps=load("indices/blobs.json")
    assert len(ps)==16
    for p in ps:
        assert p["ref"]==HEADS[str(p["pr"])]
        assert blob(p["file"])==p["blob"] and sha(p["file"])==p["sha256"]
    dep=load("index/followup-dependencies-325.json")
    assert dep["main"]==MAIN and dep["heads"]==HEADS
    assert dep["preceding_local_seal"]=="3481b01081131720b030830ba6da41b9f26c0f91"
    assert dep["release_side"]=={"pr":787,"head":RELEASE,"predecessor_paths_reported_by_root":179}
    inputs=load("indices/antecedent-pins.json")
    assert len(inputs)==8
    for p in inputs:
        assert dep["upstream_pins"][str(p["pr"])]==p["ref"]
        assert blob(p["file"])==p["blob"] and sha(p["file"])==p["sha256"]
    assert rd("sources/2516/replay_L20.py")==rd("sources/2519/replay_L20.py")
    assert sha("sources/2519/replay_L20.py")=="c6faad4ba07aff12b5ceef830da1b89fee2f88cb0dc936b2f4165b8acb56f482"
    assert rd("sources/2506/axes.json")==rd("sources/2521/axes.json")
    archive=load("indices/native-archive.json")
    assert archive["portable_basis"]=="git blobs"
    assert archive["observed_zip_sha256"]!=archive["optional_producer_zip_pin"]
    for pr in HEADS:
        for line in rd(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            s,p=line.split()
            assert sha(f"sources/{pr}/{p}")==s
    for n in (309,324):
        prefix=f"sources/wave-{n}/"
        for p,s in load(prefix+"manifest.json").items():
            if n==309 or (ROOT/(prefix+p)).is_file():
                assert sha(prefix+p)==s,(n,p)
    assert dep["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    for n in range(314,325):
        f=f"followup-dependencies-{n}.json"
        assert rd("index/"+f)==rd("sources/wave-324/index/"+f)
    for f in ("README.md","LATEST.md"):
        a,sep,b=rd("sources/wave-324/index/"+f).partition(b"\n\n")
        assert sep and b.startswith(b"**Wave 324.**")
        assert rd("index/"+f)==a+sep+rd("index/addendum.md").rstrip()+sep+b
    for f in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
        assert all(c>=32 or c in (9,10) for c in rd(f)),f
    cert=load("index/certificates.json")
    wave=cert.pop("wave-325")
    assert wave["heads"]==HEADS
    assert cert==load("sources/wave-324/index/certificates.json")
    assert wave["2519"]["denominator"]=="floor(2X)-floor(X)"
    assert wave["2519"]["onset_exponent"]==2**30 and wave["2519"]["both_endpoints"]
    assert rec("2519-single")+rec("2519-order")==rd("sources/2519/ROOT_REPLAY.txt")
    assert rec("2520")==rd("sources/2520/ROOT_REPLAY.txt")
    for v in ("single","order"):
        logs=rec("2519-"+v).decode().splitlines()
        for col,l in zip(("safe","physical"),logs[-2:]):
            a,b=l.split(" [")
            paid,total=map(int,a.split()[-2:])
            assert paid==wave["2519"]["tail_paid"]
            assert int(b.split()[-1])==wave["2519"][v][col]==cert["frozen_head_ticks"]+total+2
            assert literal_eval("["+b.split("]")[0]+"]")[4]==wave["2519"][v]["prefix"]
    old=load("sources/wave-324/index/best-onsets.json")
    cur=load("index/best-onsets.json")
    oldrow=old["targeted"].pop("1/1048576")
    assert oldrow["pr"]==2516
    assert cur["targeted"].pop("1/1048576")=={
        "pr":2519,"safe":wave["2519"]["order"]["safe"],
        "physical":wave["2519"]["order"]["physical"],"frontier":True}
    assert cur==old
    log2521=rec("2521").decode().splitlines()
    row=literal_eval(log2521[0].split(maxsplit=1)[-1])
    assert row[0]==wave["2521"]["anchor_tag"] and row[14:16]==(7627,717)
    assert row[8]==5501 and row[9]==41338 and row[16]==43465
    assert not wave["2521"]["candidate_positions_computed"] and not wave["2521"]["bridge_closed"]
    assert log2521[-1].split()[-1]==wave["2521"]["receipt_sha256"]
    ind=rec("independent").decode().splitlines()
    assert "2938520225261/1000000000000 ((79, 159, 319), (54, 109, 218))" in ind[0]
    assert str(row[7]) in ind[1] and ind[1].endswith("physical widths [41338, 43465]")
    assert "native Fricke depths 1/2" in ind[2]
    assert wave["2520"]["pure_order_is_virtual"] and wave["2520"]["all_top"]=="UNKNOWN"
    if "--run" in sys.argv or "--run-fast" in sys.argv:
        stages=[] if "--run" in sys.argv else ["scalar"]
        cmd=["sources/2519/replay_L20_prefix.py","sources/2516/replay_L20.py","sources"]
        jobs=[(".",["independent.py"],"independent"),
              ("sources/2521",["verify_high_quotient_divisor.py"],"2521"),
              ("sources/2520",["verify.py"],"2520"),
              (".",["sources/index-787/verify_index.py"],"official-index")]
        jobs.extend((".",cmd+[v]+stages,"2519-"+v) for v in ("single","order"))
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated: "+", ".join(pool.map(run,jobs)))
    print("Wave 325 seal verified",len(M),"files")


if __name__=="__main__":
    verify()

