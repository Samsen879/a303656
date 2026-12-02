"""Verify immutable Wave 330 evidence and replay exact arithmetic."""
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
RELEASE="2bbf4f456a25165dd5c7fa79d5304d77eff38d85"
TREE="9cdbdf930bdae8e87f2bdae2be351c25c0fe95a2"
HEADS={
    "2560":"f325c17cc9fb90c74a129c3ffc346245afd73f85",
    "2558":"ee2d3836eb073a375bb071ed6b11903d15fc1183",
    "2556":"cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c",
    "2559":"6b9f787a0537df6aead63e260c3a18f112a36e0a",
}
UP={"2550":"a504a6f23a88e01c62ad47e672f1009bacb872a4",
    "2554":"01a0df01913453e66928a741660418b629c04e9c"}


def rd(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(rd(f))


def sha(f):
    return sha256(rd(f)).hexdigest()


def blob(f):
    b=rd(f)
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def rec(n):
    return rd(f"receipts/{n}.txt")


def check_sources():
    files=load("manifest.json")
    observed={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and p!=ROOT/"manifest.json" and not set(p.parts)&{".git","__pycache__"}}
    assert observed==set(files),(observed-set(files),set(files)-observed)
    for f,h in files.items():
        assert sha(f)==h,f
    snap=load("indices/readback.json")
    assert all(v["base_sha"]==MAIN and v["draft"] for v in snap)
    assert {str(v["number"]):v["head_sha"] for v in snap}=={**HEADS,"787":RELEASE}
    D=load("index/followup-dependencies-330.json")
    assert D["heads"]==HEADS and D["upstream_pins"]==UP and D["main"]==MAIN
    assert D["release_side"]=={"pr":787,"head":RELEASE,"tree_reported_by_root":TREE}
    assert D["preceding_local_seal"]=="04a6613a0e265de8a013b7505bce9cbb93517834"
    assert D["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    assert [(u,v) for u,v,_ in D["edges"]]==[(2560,2558),(2560,2556),(2558,2556),(2556,2550),(2559,2554)]
    pins={**HEADS,**UP}
    for f,n in (("indices/blobs.json",26),("indices/antecedent-pins.json",17)):
        rows=load(f)
        assert len(rows)==n,(f,len(rows))
        for row in rows:
            assert pins[str(row["pr"])]==row["ref"]
            assert sha(row["file"])==row["sha256"] and blob(row["file"])==row["blob"],row
    modes={"2560":"WEIGHTED_HEXAGON_","2558":"NORMALIZED_RECTANGLE_",
           "2556":"ORDER_GAP_","2550":"JOINT_RANK_"}
    for p in (*HEADS,*UP):
        path=f"sources/{p}/"
        for line in rd(path+modes.get(p,"")+"SHA256SUMS").decode().splitlines():
            h,f=line.split()
            dst=path+f
            if p=="2558" and f=="replay_L20_order_gap.py":
                dst="sources/2556/"+f
            assert sha(dst)==h,(p,f)
    for prefix,full in (("sources/wave-329/",False),("a303656-codex-audit/updates/wave-309/",True)):
        for name,h in load(prefix+"manifest.json").items():
            if full or (ROOT/(prefix+name)).is_file():
                assert sha(prefix+name)==h,(prefix,name)
    for p in (ROOT/"a303656-stage-L20-ranked").glob("*.py"):
        assert p.read_bytes()==rd("sources/2556/"+p.name)
        if p.name!="replay_L20_order_gap.py":
            assert p.read_bytes()==rd("sources/2550/"+p.name)
    N=load("indices/archives.json")
    for dir0,field in (("2559","file"),("2554","nested_parent_file")):
        p=load(f"sources/{dir0}/pinned-parent.json")
        buf=rd(N[field])
        digest=N["sha256" if field=="file" else "nested_parent_sha256"]
        assert sha256(buf).hexdigest()==digest==p["sha256"]
        assert b64decode("".join(p["base64"]),validate=True)==buf
    with ZipFile(ROOT/N["file"]) as z:
        assert {f:sha256(z.read(f)).hexdigest() for f in z.namelist()}==N["members"]
        assert all(z.read(f)==rd("sources/2554/"+f) for f in (
            "PROOF.md","verify_192bit_order_factors.py","D13_fixed_U_primitive_divisor_gap.zip"))
    return len(files)


def check_receipts():
    C=load("index/certificates.json")
    now=C.pop("wave-330")
    prev="sources/wave-329/index/"
    assert C==load(prev+"certificates.json")
    old,new=load(prev+"best-onsets.json"),load("index/best-onsets.json")
    assert old["targeted"].pop("1/1048576")["pr"]==2550
    assert new["targeted"].pop("1/1048576")=={
        "pr":2560,"safe":now["2560"]["safe"],"physical":now["2560"]["physical"],"frontier":True}
    assert old==new
    for name in ("README.md","LATEST.md"):
        a,sep,b=rd(prev+name).partition(b"\n\n")
        assert rd("index/"+name)==a+sep+rd("index/addendum.md")+b"\n"+b
    for f in (ROOT/"index").glob("followup-dependencies-*.json"):
        if f.name!="followup-dependencies-330.json":
            assert f.read_bytes()==rd(prev+f.name)
    assert rec("2556")==rd("sources/2556/ORDER_GAP_ROOT_REPLAY.txt")
    assert rec("2558")==rd("sources/2558/NORMALIZED_RECTANGLE_ROOT_REPLAY.txt")
    combined=(b"Jensen coefficient 1.967\n"+rec("2560-jensen")+b"\nWeighted hexagon coefficient 1.818\n"+rec("2560-hex"))
    assert combined==rd("sources/2560/WEIGHTED_HEXAGON_ROOT_REPLAY.txt")
    assert now["2560"]["integer_denominator"]=="floor(2X)-floor(X)"
    assert now["2560"]["endpoints"]==["X-sigma","2X-sigma"]
    for n,s in (("2556",now["2556"]),("2558",now["2558"]),
                ("2560-jensen",now["2560"]["jensen"]),("2560-hex",now["2560"])):
        lines=rec(n).decode().splitlines()
        a=next(p for p in lines if p.startswith("order-gap rebates"))
        credits=literal_eval(a.split("rebates ",1)[-1])
        assert sum(credits)==s["credit"]
        b=next(p for p in lines if p.startswith("lower-order directed tail"))
        v=literal_eval(b.split("tail ",1)[-1])
        assert (v[0],v[2],v[3])==(2801378708131500,6874886269932490,22402026693381137)
        assert sum(v[:4])+1==s["full_tail"] and v[-1]<s["full_tail"]
        assert any("AP bits 25820" in l for l in lines) and "physical guards 1/1048576 8234311" in lines
        for col,ln in zip(("safe","physical"),lines[-2:]):
            lead,end=ln.split(" [",1)
            tail,w=map(int,lead.split()[-2:])
            nums,cap=end.split("] ",1)
            assert tail==s["full_tail"] and literal_eval("["+nums+"]")[4]==39441723363339450
            assert int(cap)==s[col]==C["frozen_head_ticks"]+w+C["reserve_ticks"]
    D=now["2559"]
    assert rec("2559")==rd("sources/2559/ROOT_REPLAY.txt")
    want=b"".join(row.split()[1]+b": OK\n" for row in rd("sources/2559/SHA256SUMS").splitlines())
    assert rec("2559-archive")==want
    rows=rec("2559").decode().splitlines()
    lanes=[literal_eval(row.split(" ",2)[-1]) for row in rows if row.startswith("COMPLETE_QUOTIENT_LANE")]
    assert [p[0] for p in lanes]==D["lane_sizes"] and all(not p[2] for p in lanes)
    vals=[literal_eval(row.split(" ",2)[-1]) for row in rows if row.startswith("WEIGHTED_SUPPORT")]
    assert [list(x[:2]) for x in vals]==D["weighted_families"]
    assert list(map(sum,zip(*(p[:2] for p in vals))))==[D["stock_addresses"],D["stock_excluded"]]
    I=rec("independent")
    for x in (b"weighted collision ratio 3s/2",b"41/45 rectangle mean 17/30",
              b"503610246420658671",b"532904971692723412",
              b"cutoff 4230241392",b"[(8301, 3239), (8279, 3172), (7582, 2886)]",
              b"[31009, 56849, 124033, 242897] 5185 each"):
        assert x in I,x


def execute(spec):
    cwd,args,n,scalar=spec
    p=subprocess.run([sys.executable,"-IB",*args],cwd=ROOT/cwd,capture_output=True,check=True)
    assert not p.stderr,(n,p.stderr)
    exp=rec(n)
    if scalar:
        exp=b"".join(f+b"\n" for f in exp.splitlines()
                     if f.startswith((b"order-gap rebates",b"order mass",b"panel ",b"caps_")))
    assert p.stdout==exp,(n,p.stdout,exp)
    return n


def main():
    p=argparse.ArgumentParser()
    m=p.add_mutually_exclusive_group()
    m.add_argument("--run",action="store_true")
    m.add_argument("--run-fast",action="store_true")
    a=p.parse_args()
    n=check_sources()
    check_receipts()
    if a.run or a.run_fast:
        s="scalar" if a.run_fast else "full"
        J=[(".",["independent.py"],"independent",False),
           (".",["sources/2556/replay_L20_order_gap.py",".",s],"2556",a.run_fast),
           (".",["sources/2558/replay_L20_normalized_rectangle.py",".",s],"2558",a.run_fast),
           (".",["sources/2560/replay_L20_hexagon.py",".",s,"jensen"],"2560-jensen",a.run_fast),
           (".",["sources/2560/replay_L20_hexagon.py",".",s,"hex"],"2560-hex",a.run_fast),
           ("sources/2559",["verify_weighted_complement.py","D13_fixed_U_192bit_order_factors.zip"],
                   "2559",False)]
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated:",", ".join(pool.map(execute,J)))
    print("Wave 330 seal verified",n,"files")


if __name__=="__main__":
    main()

