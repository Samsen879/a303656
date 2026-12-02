"""Verify immutable Wave 320 sources and receipts. Use --run for executable replay."""
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={"2502":"6cb8781e97b19db4f041d1abe27e6685752e1b25",
       "2498":"a0cfdc6b59540eedd24ccfb3a8a363ca72e85ab7",
       "2501":"7e1b72ddaadb5a64f06d3d8aca61e39e89136757"}
STAGES=("guards","tail","low","scalar")

def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(path):
    return sha256(read(path)).hexdigest()


def blob(path):
    b=read(path)
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def run(job):
    cwd,args,receipt=job
    p=subprocess.run([sys.executable,"-IB",*args],cwd=ROOT/cwd,check=True,capture_output=True)
    assert not p.stderr,(args,p.stderr)
    assert p.stdout==read(f"receipts/{receipt}.txt"),(args,p.stdout)
    return p.stdout


manifest=load("manifest.json")
actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
        if p.is_file() and p.name!=".git" and "__pycache__" not in p.parts
        and p!=ROOT/"manifest.json"}
assert actual==set(manifest),(actual-set(manifest),set(manifest)-actual)
for path,expected in manifest.items():
    assert digest(path)==expected,path

meta=load("indices/readback.json")
assert [r["number"] for r in meta]==[2502,2498,2501,787]
assert all(m["base_sha"]==MAIN for m in meta)
assert {str(m["number"]):m["head_sha"] for m in meta[:3]}==HEADS
assert meta[3]["head_sha"]=="7ef3480096210fc55deac5b14680b746b2f58667"
pins=load("indices/blobs.json")
assert len(pins)==15
for r in pins:
    assert r["ref"]==HEADS[str(r["pr"])]
    assert blob(r["file"])==r["blob"] and digest(r["file"])==r["sha256"]
for r in load("indices/analytic-pins.json"):
    assert blob(r["file"])==r["blob"] and digest(r["file"])==r["sha256"]
for w in (309,319):
    prefix=f"sources/wave-{w}/"
    for p,sha in load(prefix+"manifest.json").items():
        if w==309 or (ROOT/prefix/p).is_file():
            assert digest(prefix+p)==sha,p
assert digest("sources/wave-314/sources/2478/replay.py")=="af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae"
for pr,name in (("2502","SHA256SUMS"),("2498","ROOT_SHA256SUMS"),
                ("2501","SHA256SUMS"),("2501","ROOT_SHA256SUMS")):
    prefix=f"sources/{pr}/"
    for line in read(prefix+name).decode().splitlines():
        sha,p=line.split()
        assert digest(prefix+p)==sha,(pr,p)
for p in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
    assert all(c>=32 or c in (9,10) for c in read(p)),p
for f in ("README.md","LATEST.md"):
    h,s,r=read("sources/wave-319/index/"+f).partition(b"\n\n")
    assert s and r.startswith(b"**Wave 319.**")
    assert read("index/"+f)==h+s+read("index/addendum.md").rstrip()+s+r
assert load("sources/index-787/audit.json")["priority_prs"]==[356,367,693,*range(765,775)]
for w in range(314,320):
    p=f"followup-dependencies-{w}.json"
    assert read("index/"+p)==read("sources/wave-319/index/"+p)
archive=load("indices/native-archive.json")
assert archive["available_sha256"]!=archive["producer_optional_archive_sha256"]
assert archive["axes_byte_identical"]
assert digest("sources/2501/axes.json")==archive["axes_sha256"]

rec=lambda r:read(f"receipts/{r}.txt")
cert=load("index/certificates.json")
dep=load("index/followup-dependencies-320.json")
prior=load("sources/wave-319/index/best-onsets.json")
front=load("index/best-onsets.json")
assert cert["heads"]==dep["verified_heads"]==HEADS and cert["main"]==dep["main"]==MAIN
assert dep["preceding_local_seal"]=="bb07f28ee118509829518a5ea93432a6d66425ca"
assert cert["integer_denominator"]=="floor(2X)-floor(X)" and cert["exponent_unit"]==2**50
assert cert["tail_scale"]==10**24 and cert["probability_scale"]==10**18
assert cert["frozen_head_ticks"]==224201585006408 and cert["reserve_ticks"]==2
assert b"\\lfloor2X" in read("README.md")
assert {L:r for L,r in front["targeted"].items() if L!="1/1024"}==prior["targeted"]
assert "1/512" not in front["targeted"]
for col in ("safe","physical"):
    for L,r in front["targeted"].items():
        dominated=any(J!=L and F(J)<=F(L) and t[col]<=r[col] for J,t in front["targeted"].items())
        assert r["frontier"]== (not dominated),(L,col)
row=cert["whole_window"]["1/1024"]
assert row["Z"]==row["physical_terminal"]==2**35
assert (row["H3"],row["H5"])==(10**6,40000) and row["posterior_anchor_breakpoint"]==2**50
assert row["retained_depths"]=={"5":15,"17":8} and row["onset_exponent"]==2**40
assert b"".join(f"\n=== {s} ===\n".encode()+rec(f"2502-{s}") for s in STAGES)==read("sources/2502/ROOT_REPLAY.txt")
assert list(literal_eval(rec("2502-tail").decode().splitlines()[1].split("tail ")[1]))==row["tail_ceilings"]
assert row["tail_ceilings"][-1]+1==row["paid_tail"]
assert list(literal_eval(rec("2502-low").decode().splitlines()[1].split(maxsplit=3)[-1]))==row["direct_signed"]
for i,(col,l) in enumerate(zip(("safe","physical"),rec("2502-scalar").decode().splitlines()[1:])):
    a,b=l.split(" [")
    assert list(map(int,a.split()[-2:]))==[row["paid_tail"],row["payment"][i]]
    assert literal_eval("["+b.split("]")[0]+"]")==row["scaler_ceilings"][i]
    assert int(b.split()[-1])==row[col]==front["targeted"]["1/1024"][col]==cert["frozen_head_ticks"]+row["payment"][i]+2
scan=rec("independent-scan").splitlines()
assert scan[2].decode().split()==[str(2**28),"7313707","1/1024",*map(str,row["direct_signed"])]
assert scan[-1].endswith(b"d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a")
for p in ("2498","2501"):
    assert rec(p)==read(f"sources/{p}/ROOT_REPLAY.txt")
assert cert["2498"]["long_after_known_strict_lower"]==15579618237
assert not cert["2498"]["new_cap"] and not cert["2498"]["universal_impossibility"]
assert rec("2501").splitlines()[-1].decode().split()[-1]==cert["2501"]["standalone_replay_sha256"]

if "--run" in sys.argv:
    stages=[(".","independent.py","independent"),(".","independent_scan.py","independent-scan"),
            (".","sources/index-787/verify_index.py","official-index"),
            ("sources/2498","verify.py","2498"),("sources/2501","verify_nonunit_stock.py","2501")]
    jobs=[(cwd,[script],r) for cwd,script,r in stages]
    jobs.extend((".",["sources/2502/replay_asymmetric.py","sources",s],f"2502-{s}") for s in STAGES)
    with ThreadPoolExecutor(max_workers=6) as pool:
        for got in pool.map(run,jobs):
            sys.stdout.buffer.write(got)
print("Wave 320 seal verified",len(manifest),"files")
