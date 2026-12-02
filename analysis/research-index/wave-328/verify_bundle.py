"""Check the immutable Wave 328 package or rerun its exact receipts."""
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
import argparse
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
RELEASE="215f308a2f96fe38bcf9a18d750da06ed754731e"
HEADS={
    "2540":"c96fa5e31083d79e8959ffe832f8b2c4b85071ab",
    "2535":"08a6ff896e1e994097b4d7a2354a4b9535b0362c",
    "2537":"78d8be9484ffe0356a009d251a7aef6377ae15f9",
    "2534":"a6dfd5201a8a124088aae25ce8f62b5ced0d17a2",
    "2539":"42cbb9051f1cf4ae1fe3c17a75a5a08495b63a2c",
}
UP={
    "2529":"3954415a46f0db6fdbf4cb9a6152d603aecb6073",
    "2531":"36e269078a7ef5571fc3356dcafe33ec222f768d",
    "2532":"be7c103c537715266c8b89f3a8534f18f49f7c6c",
    "2538":"9a4e8e4a72ba44035eb81fc7a92d5118b9386623",
}


def rd(name):
    return (ROOT/name).read_bytes()


def load(name):
    return json.loads(rd(name))


def sha(name):
    return sha256(rd(name)).hexdigest()


def blob(name):
    raw=rd(name)
    return sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()


def receipt(name):
    return rd(f"receipts/{name}.txt")


def check_pins():
    M=load("manifest.json")
    fs={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
        if p.is_file() and p!=ROOT/"manifest.json" and not set(p.parts)&{".git","__pycache__"}}
    assert fs==set(M),(fs-set(M),set(M)-fs)
    for f,h in M.items():
        assert sha(f)==h,f
    meta=load("indices/readback.json")
    assert all(p["base_sha"]==MAIN and p["draft"] for p in meta)
    assert {str(p["number"]):p["head_sha"] for p in meta}=={**HEADS,"787":RELEASE}
    info=load("index/followup-dependencies-328.json")
    assert info["main"]==MAIN and info["heads"]==HEADS
    assert info["release_side"]=={"pr":787,"head":RELEASE,"predecessor_paths_reported_by_root":207}
    assert info["preceding_local_seal"]=="14a30b0aa89deae320f030d072962dc6e3789139"
    assert info["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    assert all(info["upstream_pins"][k]==v for k,v in UP.items())
    assert [(a,b) for a,b,_ in info["edges"]]==[
        (2540,2535),(2535,2529),(2540,2529),(2540,"wave-308"),(2537,2532),
        (2537,2506),(2537,2518),(2534,2531),(2539,2538)]
    refs={**info["upstream_pins"],**HEADS}
    for filename,count in (("indices/blobs.json",34),("indices/antecedent-pins.json",30)):
        entries=load(filename)
        assert len(entries)==count
        for a in entries:
            assert refs[str(a["pr"])]==a["ref"]
            assert sha(a["file"])==a["sha256"] and blob(a["file"])==a["blob"],a
    sum_names={"2540":"SHARED_PRODUCT_SHA256SUMS","2535":"PROJECTION_SHA256SUMS","2529":"ONE_SHA256SUMS"}
    for pr in (*HEADS,*UP):
        pre=f"sources/{pr}/"
        for line in rd(pre+sum_names.get(pr,"SHA256SUMS")).decode().splitlines():
            h,f=line.split()
            assert sha(pre+f)==h,(pr,f)
    archives=load("indices/native-archives.json")["2537"]
    assert archives["sha256"]=="c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d"
    assert len(archives["entries"])==7
    for f,h in archives["entries"].items():
        assert sha("sources/2537/"+f)==h,f
    for pre,complete in (("sources/wave-327/",False),("a303656-codex-audit/updates/wave-309/",True)):
        for f,h in load(pre+"manifest.json").items():
            if complete or (ROOT/(pre+f)).is_file():
                assert sha(pre+f)==h,(pre,f)
    for f in ("axes.json","bridge_case.json"):
        assert rd("sources/2537/"+f)==rd("sources/2532/"+f)
    for f in ("replay.py","q-prefix-square-support.py","q-reciprocity-prefix.py"):
        assert rd("sources/2534/"+f)==rd("sources/2531/"+f)
    assert rd("sources/2539/check_torus.py")==rd("sources/2538/check.py")
    for f in ("replay_L20.py","replay_L20_ranked.py","replay_L20_prefix.py","replay_L20_projection.py"):
        assert rd("sources/2540/"+f)==rd("sources/2535/"+f)==rd("a303656-stage-L20-ranked/"+f)
    for f in ("replay_L20.py","replay_L20_ranked.py","replay_L20_prefix.py"):
        assert rd("sources/2535/"+f)==rd("sources/2529/"+f)
    return len(M)


def check_receipts():
    C=load("index/certificates.json")
    now=C.pop("wave-328")
    prev="sources/wave-327/index/"
    assert C==load(prev+"certificates.json")
    a,b=load("index/best-onsets.json"),load(prev+"best-onsets.json")
    assert b["targeted"].pop("1/1048576")["pr"]==2529
    assert a["targeted"].pop("1/1048576")=={
         "pr":2540,"safe":now["2540"]["safe"],"physical":now["2540"]["physical"],"frontier":True}
    assert a==b
    for f in ("index/README.md","index/LATEST.md"):
        head,sep,rest=rd("sources/wave-327/"+f).partition(b"\n\n")
        assert rd(f)==head+sep+rd("index/addendum.md")+b"\n"+rest
    for p in (ROOT/"index").glob("followup-dependencies-*.json"):
        if p.name!="followup-dependencies-328.json":
            assert p.read_bytes()==rd(prev+p.name)
    common=now["2540"]["common_window"]
    assert common["endpoints"]==["X-sigma","2X-sigma"] and common["denominator"]=="floor(2X)-floor(X)"
    for pr,name in (("2540","SHARED_PRODUCT_ROOT_REPLAY.txt"),("2535","PROJECTION_ROOT_REPLAY.txt")):
        assert receipt(pr)==rd(f"sources/{pr}/{name}")
        rows=receipt(pr).decode().splitlines()
        assert rows[7]=="physical guards 1/1048576 8234311" and "AP bits 25820" in rows[6]
        for col,line in zip(("safe","physical"),rows[-2:]):
            a,b=line.split(" [",1)
            tail,paid=map(int,a.split()[-2:])
            pays,cap=b.split("] ",1)
            assert tail==common["tail_1e24"]
            assert int(cap)==now[pr][col]==C["frozen_head_ticks"]+paid+C["reserve_ticks"]
            pay=literal_eval("["+pays+"]")
            assert pay[4]==now[pr]["retained_prefix"]
            if pr=="2540":
                assert pay[1]==now[pr]["smooth"]
    for p in ("2534","2538","2539"):
        assert receipt(p)==rd(f"sources/{p}/ROOT_REPLAY.txt")
    assert receipt("2537").splitlines()[-1].split()[-1].decode()==now["2537"]["receipt"]
    z=literal_eval(receipt("2537").splitlines()[0].decode().split(" ",1)[1])
    assert z[0:3]==(1694572635,1153,289) and z[5:7]==(7760,29606)
    assert z[11:14]==(17680,18700,54538) and z[-2]==(("nonsquare",62),("square-leading-gap",2))
    I=receipt("independent")
    for mark in (b"38029/38376",b"Fraction(852951533, 24)",b"Fraction(3973558421, 160)",
                 b"62 nonsquare and leading j [1, 25921]",b"mixed exponents 3,2",b"Jacobi +1,-1"):
        assert mark in I,mark


def execute(item):
    cwd,cmd,pr,scalars=item
    r=subprocess.run([sys.executable,"-IB",*cmd],cwd=ROOT/cwd,check=True,capture_output=True)
    assert not r.stderr,(pr,r.stderr)
    expected=receipt(pr)
    if scalars:
        expected=b"".join(l+b"\n" for l in expected.splitlines()
                         if l.startswith((b"order mass",b"panel ",b"caps_")))
    assert r.stdout==expected,(pr,r.stdout,expected)
    return pr


def main():
    cli=argparse.ArgumentParser()
    mode=cli.add_mutually_exclusive_group()
    mode.add_argument("--run",action="store_true")
    mode.add_argument("--run-fast",action="store_true")
    args=cli.parse_args()
    n=check_pins()
    check_receipts()
    if args.run or args.run_fast:
        driver="scalar" if args.run_fast else "full"
        jobs=[(".",["independent.py"],"independent",False),
              (".",["sources/2540/replay_L20_shared_product.py",".",driver],"2540",args.run_fast),
              (".",["sources/2535/replay_L20_projection.py",".",driver],"2535",args.run_fast),
              ("sources/2537",["verify_top_layer.py"],"2537",False),
              ("sources/2534",["check_shared_full_powers.py"],"2534",False),
              ("sources/2538",["check.py"],"2538",False),
              ("sources/2539",["check_cayley.py"],"2539",False)]
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated:",", ".join(pool.map(execute,jobs)))
    print("Wave 328 seal verified",n,"files")


if __name__=="__main__":
    main()

