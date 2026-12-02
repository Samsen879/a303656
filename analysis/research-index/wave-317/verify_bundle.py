"""Wave 317 immutable pins, exact receipts, and standard-library/GMP replays."""
from ast import literal_eval
from base64 import b64decode
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
FROZEN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {"2487":"024424a396531398b5701f376f81eaaae6fcbd08",
         "2488":"69987b71a9e464952a4d26a00ef129dc76ce7e83"}
STAGES = ("deep","guards","tail","low","scalar")


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(path):
    return sha256(read(path)).hexdigest()


def git_blob(raw):
    return sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()


def run(args, receipt=None):
    result = subprocess.run(args,cwd=ROOT,capture_output=True,check=True)
    assert not result.stderr,(args,result.stderr)
    if receipt is not None:
        assert result.stdout==read(f"receipts/{receipt}.txt"),(args,result.stdout)
    return result.stdout


manifest=load("manifest.json")
all_paths={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
           if p.is_file() and p.name!=".git" and "__pycache__" not in p.parts
           and p!=ROOT/"manifest.json"}
assert all_paths==set(manifest),(all_paths-set(manifest),set(manifest)-all_paths)
for path,expected in manifest.items():
    assert digest(path)==expected,path

draft, spectral, official=load("indices/readback.json")
for r in (draft,spectral):
    assert r["draft"] and r["base_sha"]==FROZEN
    assert r["head_sha"]==HEADS[str(r["number"])]
assert official["number"]==787 and official["head_sha"]=="e1c2aa91b5352a0a64edd5f99809345e8980afba"
blobs=load("indices/blobs.json")
assert len(blobs)==15
for entry in blobs:
    pr=str(entry["pr"])
    assert entry["ref"]==HEADS[pr]
    path=Path(entry["file"])
    raw=read(Path("sources/committed",pr,path.name))
    assert git_blob(raw)==entry["sha"]
    assert b64decode(raw,validate=True)==read(path)
for pr in HEADS:
    prefix=f"sources/{pr}/"
    for line in read(prefix+"SHA256SUMS").decode().splitlines():
        expected,p=line.split()
        assert digest(prefix+p)==expected,p
for entry in load("indices/analytic-pins.json"):
    path=entry["file"]
    assert git_blob(read(path))==entry["blob_sha"]
    assert digest(path)==entry["sha256"]
for wave in ("309","316"):
    path=f"sources/wave-{wave}/"
    for t,expected in load(path+"manifest.json").items():
        if wave=="309" or (ROOT/path/t).is_file():
            assert digest(path+t)==expected,t
for path in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
    assert all(c>=32 or c in (9,10) for c in read(path)),path
assert b"\\lfloor2X" in read("README.md")
for path in ("README.md","LATEST.md"):
    h,s,r = read("sources/wave-316/index/"+path).partition(b"\n\n")
    assert s and r.startswith(b"**Wave 316.**")
    assert read("index/"+path)==h+s+read("index/addendum.md").rstrip()+s+r
assert load("sources/index-787/audit.json")["priority_prs"]==[356,367,693,*range(765,775)]

deps=load("index/followup-dependencies-317.json")
cert=load("index/certificates.json")
old=load("sources/wave-316/index/best-onsets.json")
new=load("index/best-onsets.json")
assert deps["verified_heads"]==cert["heads"]==HEADS
assert deps["preceding_local_seal"]=="46c64fa3a4caa7281718c2f343a18873693fab41"
assert deps["previous_followup"]=="followup-dependencies-316.json"
assert cert["main"]==deps["frozen_main"]==FROZEN
assert cert["denominator"]=="floor(2X)-floor(X)" and cert["exponent_unit"]==2**50
assert cert["probability_scale"]==10**18 and cert["tail_scale"]==10**24
assert cert["head_ticks"]==224201585006408 and cert["reserve_ticks"]==2
assert new["earlier_family"]==old["earlier_family"] and new["earlier_family_frontier"]==[]
assert {k:v for k,v in new["targeted"].items() if k!="1"}==old["targeted"]
assert new["architecture_only"]==["92","603"]
row=cert["whole_window"]["1"]
assert row["Z"]==row["terminal_projection"]==2**48 and row["posterior_anchor_breakpoint"]==2**50
assert row["depths"]=={"2":48,"3":30,"5":20,"17":11}
for col in ("safe","physical"):
    assert new["targeted"]["1"][col]==row[col]>new["targeted"]["2"][col]>new["targeted"]["93"][col]
    for L,r in new["targeted"].items():
        dominated = any(int(J)<=int(L) and t[col]<=r[col] and J!=L
                        for J,t in new["targeted"].items())
        assert r["frontier"]==(not dominated),(col,L)
receipt=lambda stage:read(f"receipts/2487-{stage}.txt")
merged=b"".join(f"\n=== {s} ===\n".encode()+receipt(s) for s in STAGES)
assert merged==read("sources/2487/ROOT_REPLAY.txt")
assert [int(l.split()[-1]) for l in receipt("tail").splitlines()[1:]]==row["directed_tail"]
assert max(row["directed_tail"])+1==row["paid_tail"]
assert list(literal_eval(receipt("low").decode().splitlines()[1].split(maxsplit=3)[-1]))==row["direct_signed"]
for j,(col,line) in enumerate(zip(("safe","physical"),receipt("scalar").decode().splitlines()[1:])):
    left,right=line.split(" [")
    assert list(map(int,left.split()[-2:]))==[row["paid_tail"],row["payment"][j]]
    assert literal_eval("["+right.split("]")[0]+"]")==row["outward_ceilings"][j]
    assert int(right.split()[-1])==row[col]==cert["head_ticks"]+row["payment"][j]+cert["reserve_ticks"]
scan=read("receipts/independent-scan.txt").splitlines()
assert list(map(int,scan[2].split()))==[2**28,7313707,1,*row["direct_signed"]]
assert scan[-1].endswith(b"d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a")
assert b"".join(read(f"receipts/2488-frontier-{j}.txt") for j in (1,2,0))==read("sources/2488/frontier-receipt.txt")
assert b"SHORT-PASS\n"+b"".join(read(f"receipts/2488-anchor-{j}.txt") for j in (25,11))==read("sources/2488/root-receipt.txt")
assert cert["H91"]["open"]==["all-top block","unrestricted stock"]

def py(script,*args):
    return [sys.executable,"-IB",script,*args]

runs=[
    (py("sources/index-787/verify_index.py"),"official-priority-index"),
    (py("sources/2487/verify_deep_power.py"),"2487-deep"),
    (py("sources/2488/verify_short.py"),"2488-short"),
    (py("independent.py"),"independent"),
]
runner=py("sources/2487/replay_L1.py","sources/2487/replay_L2.py","sources")
if "--quick" not in sys.argv:
    runs.extend((runner+[s],f"2487-{s}") for s in ("guards","tail","scalar"))
if "--full" in sys.argv:
    runs.extend(((runner+["low"],"2487-low"),(py("independent_scan.py"),"independent-scan")))
    with TemporaryDirectory(prefix="a303656-wave317-") as temp:
        for name in ("anchor","frontier"):
            target=str(Path(temp,name))
            run(["g++","-std=c++17","-O2",f"sources/2488/{name}.cpp","-lgmpxx","-lgmp","-o",target])
            params=(25,11) if name=="anchor" else (1,2,0)
            runs.extend(([target,str(k)],f"2488-{name}-{k}") for k in params)
        with ThreadPoolExecutor(max_workers=5) as pool:
            for out in pool.map(lambda job: run(*job),runs):
                sys.stdout.buffer.write(out)
else:
    for args,pin in runs:
        sys.stdout.buffer.write(run(args,pin))
print("Wave 317 seal verified",len(manifest),"files")
