"""Verify Wave 326 file pins, scoped receipts, index delta and optional exact replays."""
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MAIN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
RELEASE = "9968ea02cb44b90dd2f93df83fca976d856d068f"
HEADS = {
    "2522": "1290a63049479107becce46ea919f0506308a8c4",
    "2524": "0af85b722b1eac34c04fef5a048cc684b9787caf",
    "2525": "f80235311247d6516660e1efd8da9a675b10e5e4",
    "2526": "9c6256023abadb4b874075004bc69ee6884b20ba",
}
UP = {
    "2519": "89619c6ec9d5c84193bcf66fdb7f328b1ce90a54",
    "2521": "f66263a4b7ee8ac8e23f636e8d57935fe1df19e4",
}


def rd(name):
    return (ROOT / name).read_bytes()


def load(name):
    return json.loads(rd(name))


def sha(name):
    return sha256(rd(name)).hexdigest()


def blob(name):
    raw = rd(name)
    return sha1(f"blob {len(raw)}".encode() + b"\0" + raw).hexdigest()


def receipt(name):
    return rd(f"receipts/{name}.txt")


def check_pins():
    manifest = load("manifest.json")
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and p != ROOT/"manifest.json"
              and ".git" not in p.parts and "__pycache__" not in p.parts}
    assert set(manifest) == actual, (set(manifest)-actual,actual-set(manifest))
    for name,digest in manifest.items():
        assert sha(name) == digest, name
    meta = load("indices/readback.json")
    assert all(p["base_sha"] == MAIN and p["draft"] for p in meta)
    seen = {str(p["number"]):p["head_sha"] for p in meta}
    assert seen == {**HEADS,"2521":UP["2521"],"787":RELEASE}
    dep = load("index/followup-dependencies-326.json")
    assert dep["main"] == MAIN and dep["heads"] == HEADS
    assert dep["release_side"] == {"pr":787,"head":RELEASE,"predecessor_paths_reported_by_root":174}
    for k,ref in UP.items():
        assert dep["upstream_pins"][k] == ref
    assert dep["priority_prs"] == load("sources/index-787/audit.json")["priority_prs"]
    assert [(a,b) for a,b,_ in dep["edges"]][:5] == [
        (2526,2525),(2525,2522),(2522,2519),(2522,"wave-308"),(2524,2521)]
    direct = load("indices/blobs.json")
    inherited = load("indices/antecedent-pins.json")
    assert len(direct) == 28 and len(inherited) == 16
    refs = {**HEADS,**dep["upstream_pins"]}
    for p in direct+inherited:
        assert refs[str(p["pr"])] == p["ref"],p
        assert sha(p["file"]) == p["sha256"] and blob(p["file"]) == p["blob"],p
    manifests = {"2519":"SHA256SUMS","2521":"SHA256SUMS","2522":"SHA256SUMS",
                 "2524":"SHA256SUMS","2525":"CYCLE_SHA256SUMS","2526":"FIBER_SHA256SUMS"}
    for pr,name in manifests.items():
        prefix=f"sources/{pr}/"
        for line in rd(prefix+name).decode().splitlines():
            digest,filename=line.split()
            assert sha(prefix+filename)==digest,(pr,filename)
    archived=load("indices/native-archive.json")
    assert len(archived["entries"])==7
    assert archived["observed_zip_sha256"]=="c066b2e67e2459fd726b01fd9a5a82e39bf6fb8c435d6f24a6c03f9963d07db2"
    assert all(sha("sources/2524/"+f)==v for f,v in archived["entries"].items())
    for w in (309,325):
        prefix=f"sources/wave-{w}/"
        for name,digest in load(prefix+"manifest.json").items():
            if w==309 or (ROOT/(prefix+name)).is_file():
                assert sha(prefix+name)==digest,(w,name)
    for f in ("axes.json","bridge_case.json"):
        assert rd("sources/2524/"+f)==rd("sources/2521/"+f)
    assert rd("sources/2524/axes.json")==rd("sources/2506/axes.json")
    for pr in (2522,2525,2526):
        assert rd(f"sources/{pr}/replay_L20.py")==rd("sources/2519/replay_L20.py")
        assert rd(f"sources/{pr}/replay_L20_prefix.py")==rd("sources/2519/replay_L20_prefix.py")
    for pr in (2525,2526):
        assert rd(f"sources/{pr}/replay_L20_ranked.py")==rd("sources/2522/replay_L20_ranked.py")
    assert rd("sources/2526/replay_L20_cycle.py")==rd("sources/2525/replay_L20_cycle.py")
    return len(manifest)


def check_receipts():
    prior="sources/wave-325/"
    cert=load("index/certificates.json")
    wave=cert.pop("wave-326")
    assert cert==load(prior+"index/certificates.json")
    front=load("index/best-onsets.json")
    old=load(prior+"index/best-onsets.json")
    assert old["targeted"].pop("1/1048576")["pr"]==2519
    assert front["targeted"].pop("1/1048576")=={
        "pr":2526,"safe":142057755979009377,"physical":142025638256370346,
        "frontier":True}
    assert front==old
    for f in ("README.md","LATEST.md"):
        orig,sep,tail=rd(prior+"index/"+f).partition(b"\n\n")
        assert sep and rd("index/"+f)==orig+sep+rd("index/addendum.md")+b"\n"+tail
    for f in (ROOT/"index").glob("followup-dependencies-*.json"):
        if "326." not in f.name:
            assert f.read_bytes()==rd(prior+"index/"+f.name)
    assert receipt("2522")==rd("sources/2522/ROOT_REPLAY.txt")
    assert receipt("2525")==rd("sources/2525/CYCLE_ROOT_REPLAY.txt")
    assert receipt("2526-controls")+receipt("2526")==rd("sources/2526/FIBER_ROOT_REPLAY.txt")
    assert receipt("2526-controls").startswith(b"native cycle cases 21932 ")
    assert receipt("2525-controls").startswith(b"native cycle cases 4661 ")
    assert wave["common_whole_window"]["denominator"]=="floor(2X)-floor(X)"
    assert wave["common_whole_window"]["endpoints"]==["X-sigma","2X-sigma"]
    assert not wave["2526"]["349_extra_refund_paid"]
    for pr in ("2522","2525","2526"):
        rows=receipt(pr).decode().splitlines()
        assert "AP bits 25820" in rows[6]
        assert rows[7]=="physical guards 1/1048576 8234311"
        for col,line in zip(("safe","physical"),rows[-2:]):
            before,after=line.split(" [",1)
            tail,paid=map(int,before.split()[-2:])
            row,cap=after.split("] ")
            nums=literal_eval("["+row+"]")
            assert tail==wave["common_whole_window"]["tail_upper_1e24"]
            assert int(cap)==wave[pr][col]==cert["frozen_head_ticks"]+paid+2
            assert nums[1]==wave[pr]["smooth"] and nums[4]==wave[pr]["retained_prefix"]
    a=receipt("2524").splitlines()
    b=receipt("2524-sturm").splitlines()
    assert a==b[1:] and b[0]==b"ANNULUS_STURM 1 0"
    assert a[-1].split()[-1].decode()==wave["2524"]["receipt_sha256"]
    assert receipt("2521").splitlines()[-1].split()[-1].decode()==cert["wave-325"]["2521"]["receipt_sha256"]
    assert wave["2524"]["outer_divisor_count"]==0 and not wave["2524"]["whole_bridge_closed"]
    ind=receipt("independent").decode()
    assert "(5, 1, 6, 1, 2, 4, 2)" in ind and "endpoint variations (1, 1)" in ind
    assert "38920 post-first-cycle" in ind and "right-end Abel" in ind


def run(job):
    cwd,args,tag,scalar=job
    r=subprocess.run([sys.executable,"-IB",*args],cwd=ROOT/cwd,
                     check=True,capture_output=True)
    assert not r.stderr,(tag,r.stderr)
    expect=receipt(tag)
    if scalar:
        expect=b"".join(x+b"\n" for x in expect.splitlines()
                        if x.startswith((b"order mass",b"panel ",b"caps_")))
    assert r.stdout==expect,(tag,r.stdout,expect)
    return tag


def repeat(scalar):
    jobs=[
        (".",["independent.py"],"independent",False),
        ("sources/2521",["verify_high_quotient_divisor.py"],"2521",False),
        ("sources/2524",["verify_high_quotient_annulus.py"],"2524",False),
        ("sources/2524",["verify_high_quotient_annulus.py","--sturm"],"2524-sturm",False),
        ("sources/2525",["replay_L20_cycle.py","--controls"],"2525-controls",False),
        ("sources/2526",["replay_L20_fibers.py","--controls","replay_L20_cycle.py"],"2526-controls",False),
    ]
    for pr in (2522,2525,2526):
        parts=["ranked","prefix",""]
        if pr>=2525:
            parts.insert(0,"cycle")
        if pr>=2526:
            parts.insert(0,"fibers")
        args=[f"replay_L20{'_'+part if part else ''}.py" for part in parts]
        jobs.append((f"sources/{pr}",args+[".."]+(["scalar"] if scalar else []),str(pr),scalar))
    with ThreadPoolExecutor(max_workers=4) as pool:
        print("Repeated:",", ".join(pool.map(run,jobs)))


if __name__=="__main__":
    if len(sys.argv)>2 or (len(sys.argv)==2 and sys.argv[1] not in ("--run","--run-fast")):
        raise SystemExit("usage: verify_bundle.py [--run | --run-fast]")
    count=check_pins()
    check_receipts()
    if len(sys.argv)==2:
        repeat(sys.argv[1]=="--run-fast")
    print("Wave 326 seal verified",count,"files")

