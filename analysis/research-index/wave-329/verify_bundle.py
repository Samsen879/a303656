"""Check the immutable Wave 329 evidence, or replay the closed receipts."""
from ast import literal_eval
from base64 import b64decode
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
from zipfile import ZipFile
import argparse
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
RELEASE="8772e4632025ae34794a50e62d364a8fdc8daf2c"
HEADS={
    "2550":"a504a6f23a88e01c62ad47e672f1009bacb872a4",
    "2545":"b2dde4f8b091781936c7fc656dcfccc08d8316f8",
    "2544":"4f3862b71e3b85a3b34a63da11623f4a19aca651",
    "2547":"0707812f268b955517a61137c0e67ed5c82e499e",
}
UP={
    "2540":"c96fa5e31083d79e8959ffe832f8b2c4b85071ab",
    "2537":"78d8be9484ffe0356a009d251a7aef6377ae15f9",
    "2516":"2c29fae0a17b53d3c19eb76e68eba39b643f6395",
    "2499":"1740be5f81c5ea919a38d8b7611e7f93dc769c1f",
}


def rd(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(rd(f))


def sha(f):
    return sha256(rd(f)).hexdigest()


def blob(f):
    d=rd(f)
    return sha1(f"blob {len(d)}".encode()+b"\0"+d).hexdigest()


def rec(n):
    return rd(f"receipts/{n}.txt")


def check_sources():
    M=load("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p!=ROOT/"manifest.json"
            and not set(p.parts)&{".git","__pycache__"}}
    assert actual==set(M),(actual-set(M),set(M)-actual)
    for f,h in M.items():
        assert sha(f)==h,f
    contents=load("indices/readback.json")
    assert all(a["base_sha"]==MAIN and a["draft"] for a in contents)
    assert {str(a["number"]):a["head_sha"] for a in contents}=={**HEADS,"787":RELEASE}
    D=load("index/followup-dependencies-329.json")
    assert D["main"]==MAIN and D["heads"]==HEADS and D["upstream_pins"]==UP
    assert D["release_side"]=={"pr":787,"head":RELEASE,"predecessor_paths_reported_by_root":219}
    assert D["preceding_local_seal"]=="1a62be0f8f85ab7bd6b6811181b60d7f083ab119"
    assert D["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    assert [(p,q) for p,q,_ in D["edges"]]==[
        (2550,2545),(2550,2516),(2545,2540),(2547,2544),(2544,2537),(2544,2499)]
    refs={**HEADS,**UP}
    for f,n in (("indices/blobs.json",34),("indices/antecedent-pins.json",18)):
        rows=load(f)
        assert len(rows)==n
        for a in rows:
            assert refs[str(a["pr"])]==a["ref"]
            assert sha(a["file"])==a["sha256"] and blob(a["file"])==a["blob"],a
    nails={"2550":"JOINT_RANK_SHA256SUMS","2545":"DIRECTED_PHASE_SHA256SUMS",
           "2540":"SHARED_PRODUCT_SHA256SUMS"}
    for n in (*HEADS,"2540","2537"):
        pre=f"sources/{n}/"
        for line in rd(pre+nails.get(n,"SHA256SUMS")).decode().splitlines():
            h,f=line.split()
            assert sha(pre+f)==h,(n,f)
    for prefix,full in (("sources/wave-328/",False),("a303656-codex-audit/updates/wave-309/",True)):
        for f,h in load(prefix+"manifest.json").items():
            if full or (ROOT/(prefix+f)).is_file():
                assert sha(prefix+f)==h,(prefix,f)
    for f in (ROOT/"a303656-stage-L20-ranked").glob("*.py"):
        assert f.read_bytes()==rd("sources/2550/"+f.name)==rd("sources/2545/"+f.name)
        if f.name!="replay_L20_directed_phase.py":
            assert f.read_bytes()==rd("sources/2540/"+f.name)
    assert rd("sources/2550/replay_L20.py")==rd("sources/2516/replay_L20.py")
    N=load("indices/archives.json")
    assert len(N)==3
    for n,name in (("2544","pin-linked.json"),("2544","pin-shallow.json"),("2547","pinned-parent.json")):
        j=load(f"sources/{n}/{name}")
        doc=N[j["filename"]]
        assert sha(doc["file"])==doc["sha256"]==j["sha256"]
        assert b64decode("".join(j["base64"]),validate=True)==rd(doc["file"])
        with ZipFile(ROOT/doc["file"]) as z:
            assert {x:sha256(z.read(x)).hexdigest() for x in z.namelist()}==doc["members"]
            if "linked_slopes" in doc["file"]:
                assert z.read("compact_stock.txt")==rd("sources/2499/compact_stock.txt")
            if "top_complement" in doc["file"]:
                assert all(z.read(x)==rd("sources/2537/"+x) for x in z.namelist())
            if "common_order" in doc["file"]:
                assert all(z.read(x)==rd("sources/2544/"+x) for x in (
                    "PROOF.md","verify_common_order_bridge.py",
                    "D13_fixed_U_linked_slopes_13adic.zip","D13_fixed_U_shallow_top_complement.zip"))
    return len(M)


def check_receipts():
    C=load("index/certificates.json")
    now=C.pop("wave-329")
    prev="sources/wave-328/index/"
    assert C==load(prev+"certificates.json")
    old,new=load(prev+"best-onsets.json"),load("index/best-onsets.json")
    assert old["targeted"].pop("1/1048576")["pr"]==2540
    assert new["targeted"].pop("1/1048576")=={
        "pr":2550,"safe":now["2550"]["safe"],"physical":now["2550"]["physical"],"frontier":True}
    assert old==new
    for name in ("README.md","LATEST.md"):
        h,sep,t=rd(prev+name).partition(b"\n\n")
        assert rd("index/"+name)==h+sep+rd("index/addendum.md")+b"\n"+t
    for p in (ROOT/"index").glob("followup-dependencies-*.json"):
        if p.name!="followup-dependencies-329.json":
            assert p.read_bytes()==rd(prev+p.name)
    for n,filename in (("2550","JOINT_RANK_ROOT_REPLAY.txt"),("2545","DIRECTED_PHASE_ROOT_REPLAY.txt"),
                       ("2544","ROOT_REPLAY.txt"),("2547","ROOT_REPLAY.txt")):
        assert rec(n)==rd(f"sources/{n}/{filename}")
    assert now["2550"]["actual_endpoints"]==["X-sigma","2X-sigma"]
    assert now["2550"]["actual_denominator"]=="floor(2X)-floor(X)"
    t=now["2550"]
    carry=[t["remaining_tail_rows"][0],t["new_off_diagonal"],*t["remaining_tail_rows"][1:]]
    assert t["complete_tail_paid"]==sum(carry)+1
    for n,tail,high,prfx in (("2550",t["complete_tail_paid"],t["high_omitted_invoice"],t["retained_prefix_unchanged"]),
                            ("2545",1161265482257150324,now["2545"]["smooth_invoice"],now["2545"]["retained_prefix"])):
        rows=rec(n).decode().splitlines()
        assert "AP bits 25820" in rows[6] and rows[7]=="physical guards 1/1048576 8234311"
        if n=="2550":
            v=literal_eval(rows[8].split("tail ",1)[-1])
            assert list(v[:4])==carry and v[4]<tail
        for col,ln in zip(("safe","physical"),rows[-2:]):
            a,b=ln.split(" [",1)
            tail0,w=map(int,a.split()[-2:])
            nums,cap=b.split("] ",1)
            val=literal_eval("["+nums+"]")
            assert tail0==tail and val[1]==high and val[4]==prfx
            assert int(cap)==now[n][col]==C["frozen_head_ticks"]+w+C["reserve_ticks"]
    w44=next(r.split() for r in rec("2544").decode().splitlines() if r.startswith("ATOMIC_FULL_BRIDGE"))
    assert w44[1:]==["1542","58121","6371","0",now["2544"]["receipt"]]
    w47=next(r for r in rec("2547").decode().splitlines() if r.startswith("TERMINAL "))
    assert w47==f'TERMINAL [171652, 18959, 0, 0] {now["2547"]["receipt"]}'
    I=rec("independent")
    for q in (b"673005679032534044",b"675965003124532075",b"705083970703979172",
              b"(Fraction(3, 4), Fraction(49, 144))",b"269517888 hits [(29, 1326817), (33, 2084833)]",
              b"(1542, 58121, 6371) (4553, 171652, 18959)"):
        assert q in I
    for n in ("2544","2547"):
        want=b"".join(line.split()[1]+b": OK\n" for line in rd(f"sources/{n}/SHA256SUMS").splitlines())
        assert rec(n+"-archive")==want


def execute(obj):
    cwd,args,n,scalar=obj
    p=subprocess.run([sys.executable,"-IB",*args],cwd=ROOT/cwd,capture_output=True,check=True)
    assert not p.stderr,(n,p.stderr)
    expected=rec(n)
    if scalar:
        expected=b"".join(x+b"\n" for x in expected.splitlines()
                           if x.startswith((b"order mass",b"panel ",b"caps_")))
    assert p.stdout==expected,(n,p.stdout,expected)
    return n


def main():
    p=argparse.ArgumentParser()
    m=p.add_mutually_exclusive_group()
    m.add_argument("--run",action="store_true")
    m.add_argument("--run-fast",action="store_true")
    a=p.parse_args()
    size=check_sources()
    check_receipts()
    if a.run or a.run_fast:
        s="scalar" if a.run_fast else "full"
        jobs=[(".",["independent.py"],"independent",False),
              (".",["sources/2550/replay_L20_joint_rank.py",".",s],"2550",a.run_fast),
              (".",["sources/2545/replay_L20_directed_phase.py",".",s],"2545",a.run_fast),
              ("sources/2544",["verify_common_order_bridge.py","D13_fixed_U_shallow_top_complement.zip",
                               "D13_fixed_U_linked_slopes_13adic.zip"],"2544",False),
              ("sources/2547",["verify_divisor_gap.py","D13_fixed_U_common_order_bridge.zip"],"2547",False)]
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated:",", ".join(pool.map(execute,jobs)))
    print("Wave 329 seal verified",size,"files")


if __name__=="__main__":
    main()

