"""Validate the Wave 327 evidence tree and optionally rebuild the receipts."""
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
import argparse
import importlib.util
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
RELEASE="3febd6cdb5fadf04df0ca22f05cadb9de605ab24"
HEADS={
    "2529":"3954415a46f0db6fdbf4cb9a6152d603aecb6073",
    "2527":"ac606a9cb6eb40448b0bdc312c65a8e908291bdd",
    "2532":"be7c103c537715266c8b89f3a8534f18f49f7c6c",
    "2531":"36e269078a7ef5571fc3356dcafe33ec222f768d",
}
ANCESTORS={
    "2528":"708968e8caf3fe604f5d3ade3556a2dee090513d",
    "2523":"a09c2be9e10c666dbb235cf2006a9b412f0662f7",
    "2526":"9c6256023abadb4b874075004bc69ee6884b20ba",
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
    return rd("receipts/"+name+".txt")


def check_pins():
    M=load("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p!=ROOT/"manifest.json"
            and not any(z in {".git","__pycache__"} for z in p.parts)}
    assert set(M)==actual,(set(M)-actual,actual-set(M))
    for f,h in M.items():
        assert sha(f)==h,f
    meta=load("indices/readback.json")
    assert all(a["base_sha"]==MAIN and a["draft"] for a in meta)
    assert {str(a["number"]):a["head_sha"] for a in meta}=={
        **HEADS,"787":RELEASE,"2528":ANCESTORS["2528"]}
    f=load("index/followup-dependencies-327.json")
    assert f["main"]==MAIN and f["heads"]==HEADS
    assert f["release_side"]=={"pr":787,"head":RELEASE,"predecessor_paths_reported_by_root":194}
    assert f["preceding_local_seal"]=="2da40fd076bd1c8ede47bf8ee59f01b0ab5cb4c9"
    assert f["priority_prs"]==load("sources/index-787/audit.json")["priority_prs"]
    assert all(f["upstream_pins"][k]==v for k,v in ANCESTORS.items())
    edges=[(a,b) for a,b,_ in f["edges"]]
    assert edges==[(2529,2526),(2529,"wave-308"),(2527,2506),(2527,2518),
                   (2532,2527),(2532,2506),(2531,2528),(2528,2523)]
    refs={**HEADS,**f["upstream_pins"]}
    for filename,count in (("indices/blobs.json",36),("indices/antecedent-pins.json",19)):
        source=load(filename)
        assert len(source)==count
        for a in source:
            assert refs[str(a["pr"])]==a["ref"],a
            assert sha(a["file"])==a["sha256"] and blob(a["file"])==a["blob"],a
    sum_names={"2526":"FIBER_SHA256SUMS","2529":"ONE_SHA256SUMS"}
    for pr in (2523,2526,*map(int,HEADS),2528):
        pre=f"sources/{pr}/"
        for line in rd(pre+sum_names.get(str(pr),"SHA256SUMS")).decode().splitlines():
            digest,filename=line.split()
            assert sha(pre+filename)==digest,(pr,filename)
    for pr,num in (("2527",7),("2532",6)):
        a=load("indices/native-archives.json")[pr]
        assert len(a["entries"])==num
        assert all(sha(f"sources/{pr}/{p}")==d for p,d in a["entries"].items())
    for n in (309,326):
        pre=f"sources/wave-{n}/"
        for f,h in load(pre+"manifest.json").items():
            if n==309 or (ROOT/(pre+f)).is_file():
                assert sha(pre+f)==h,(n,f)
    for f in ("axes.json","bridge_case.json"):
        assert rd("sources/2527/"+f)==rd("sources/2532/"+f)
    assert any(a["pr"]==2506 and a["file"]=="sources/2527/axes.json"
               and a["blob"]=="08803af8305d7f7917a19729838fd394c43eda70"
               for a in load("indices/antecedent-pins.json"))
    for module in ("replay_L20","replay_L20_cycle","replay_L20_fibers",
                   "replay_L20_ranked","replay_L20_prefix"):
        assert rd(f"sources/2529/{module}.py")==rd(f"sources/2526/{module}.py")
    for module in ("replay","q-reciprocity-prefix","q-prefix-square-support"):
        assert len({sha(f"sources/{pr}/{module}.py") for pr in (2523,2528,2531)})==1
    return len(M)


def check_receipts():
    c=load("index/certificates.json")
    w=c.pop("wave-327")
    prev="sources/wave-326/index/"
    assert c==load(prev+"certificates.json")
    x,y=load("index/best-onsets.json"),load(prev+"best-onsets.json")
    assert y["targeted"].pop("1/1048576")["pr"]==2526
    assert x["targeted"].pop("1/1048576")=={
        "pr":2529,"safe":w["2529"]["safe"],"physical":w["2529"]["physical"],"frontier":True}
    assert x==y
    for name in ("README.md","LATEST.md"):
        head,sep,tail=rd(prev+name).partition(b"\n\n")
        assert rd("index/"+name)==head+sep+rd("index/addendum.md")+b"\n"+tail
    for f in (ROOT/"index").glob("followup-dependencies-*.json"):
        if f.name!="followup-dependencies-327.json":
            assert f.read_bytes()==rd(prev+f.name)
    assert receipt("2529-bernstein")==b"nonnegative Bernstein coefficients 16 1652\n"
    assert receipt("2529-native").startswith(b"native cycle cases 21932 maximum 1 ")
    assert (receipt("2529-bernstein")+receipt("2529-native")+receipt("2529-window")
            ==rd("sources/2529/ONE_ROOT_REPLAY.txt"))
    for pr in (2523,2528,2531):
        assert receipt(str(pr))==rd(f"sources/{pr}/ROOT_REPLAY.txt")
    rows=receipt("2529-window").decode().splitlines()
    assert rows[7]=="physical guards 1/1048576 8234311" and "AP bits 25820" in rows[6]
    for col,line in zip(("safe","physical"),rows[-2:]):
        pre,out=line.split(" [",1)
        bq,total=map(int,pre.split()[-2:])
        cells,cap=out.split("] ")
        ledger=literal_eval("["+cells+"]")
        assert bq==w["2529"]["tail_1e24"]
        assert int(cap)==w["2529"][col]==c["frozen_head_ticks"]+total+c["reserve_ticks"]
        assert ledger[1]==w["2529"]["smooth"] and ledger[4]==w["2529"]["retained_prefix"]
    assert w["2529"]["endpoints"]==["X-sigma","2X-sigma"]
    assert w["2529"]["denominator"]=="floor(2X)-floor(X)"
    a=receipt("2527").splitlines()
    b=receipt("2527-sturm").splitlines()
    assert a==[i for i in b if not i.startswith(b"DEEP_STURM")]
    assert [i for i in b if i.startswith(b"DEEP_STURM")]==[b"DEEP_STURM 1 1 0",b"DEEP_STURM 2 1 0"]
    for pr in ("2527","2532"):
        assert receipt(pr).splitlines()[-1].split()[-1].decode()==w[pr]["receipt"]
    independent=receipt("independent")
    assert b"96, 96, 96, 96, 64, 96, 88, 132, 132, 96, 132, 132, 88, 132, 88, 88) 1652" in independent
    assert b"(1, 1)), (2, (1, 1), (2, 2))" in independent and b"refinement 8946" in independent
    assert b"28/29, 28/29, -1/29" in independent


def repeat(job):
    cwd,args,tag,scalar=job
    p=subprocess.run([sys.executable,"-IB",*args],cwd=ROOT/cwd,capture_output=True,check=True)
    assert not p.stderr,(tag,p.stderr)
    expected=receipt(tag)
    if scalar:
        expected=b"".join(x+b"\n" for x in expected.splitlines()
                          if x.startswith((b"order mass",b"panel ",b"caps_")))
    assert p.stdout==expected,(tag,p.stdout,expected)
    return tag


def main():
    cli=argparse.ArgumentParser()
    modes=cli.add_mutually_exclusive_group()
    modes.add_argument("--run",action="store_true",help="repeat all physical and native checks")
    modes.add_argument("--run-fast",action="store_true",help="repeat physical scalars without the full scan")
    args=cli.parse_args()
    n=check_pins()
    check_receipts()
    if args.run or args.run_fast:
        w=["replay_L20_"+s+".py" for s in ("one","fibers","cycle","ranked","prefix")]
        w+=["replay_L20.py",".."]
        jobs=[
            (".",["independent.py"],"independent",False),
            ("sources/2527",["verify_bridge_deep_phase.py"],"2527",False),
            ("sources/2527",["verify_bridge_deep_phase.py","--sturm"],"2527-sturm",False),
            ("sources/2532",["verify_shallow_support.py"],"2532",False),
            ("sources/2531",["check_gcd29_graph.py"],"2531",False),
            ("sources/2528",["check_reflection_moment.py"],"2528",False),
            ("sources/2523",["check_shared_square.py"],"2523",False),
            ("sources/2529",["replay_L20_one.py","--native","replay_L20_fibers.py",
                             "replay_L20_cycle.py"],"2529-native",False),
            ("sources/2529",w+(["scalar"] if args.run_fast else []),"2529-window",args.run_fast),
        ]
        if importlib.util.find_spec("sympy") is not None:
            jobs.append(("sources/2529",["replay_L20_one.py","--certificate"],"2529-bernstein",False))
        with ThreadPoolExecutor(max_workers=4) as pool:
            print("Repeated:",", ".join(pool.map(repeat,jobs)))
    print("Wave 327 seal verified",n,"files")


if __name__=="__main__":
    main()

