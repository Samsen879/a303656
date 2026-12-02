"""Verify the Wave 316 snapshot, original inputs and portable exact replays."""
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = {"2485": "replay_L2.py", "2486": "replay93.py"}
STAGES = ("guards", "tail", "low", "scalar")


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(path):
    return sha256(read(path)).hexdigest()


def git_blob(path):
    raw = read(path)
    return sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()


def run(row):
    script,args,expected = row
    result = subprocess.run([sys.executable,"-IB",script,*args],
                            check=True,cwd=ROOT,capture_output=True)
    assert not result.stderr,(script,args,result.stderr)
    assert result.stdout==expected,(script,args,result.stdout)
    return result.stdout


manifest = load("manifest.json")
actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
          if p.is_file() and p.name!=".git" and "__pycache__" not in p.parts
          and p!=ROOT/"manifest.json"}
assert set(manifest)==actual,(set(manifest)-actual,actual-set(manifest))
for path,expected in manifest.items():
    assert digest(path)==expected,path

deps = load("indices/dependencies.json")
assert deps["frozen_main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
assert deps["official_index_readback"]=="8ea15c75675c5dc7457be1116285949ed059e330"
assert deps["previous_wave_315_seal"]=="a70ad6e14abb4c20c84f6b5bac9104d686376469"
assert deps["heads"]["2485"]=="fca0f3d31af9a43bb4e709f089752aec8c670666"
assert deps["heads"]["2486"]=="a76615a1291b3ec2643b3cdf9d13b218b736dd11"
blobs = load("indices/blobs.json")
assert len(blobs)==10
for entry in blobs:
    assert entry["ref"]==deps["heads"][str(entry["pr"])]
    assert git_blob(entry["file"])==entry["sha"],entry["file"]
for group in ("official_blob_pins","antecedent_blobs"):
    for path,expected in deps[group].items():
        assert git_blob(path)==expected,path
for path,expected in deps["archive_sha256"].items():
    assert digest(path)==expected,path
for group in ("wave-309","wave-315"):
    archive = "sources/"+group
    for path,expected in load(archive+"/manifest.json").items():
        if group=="wave-309" or (ROOT/archive/path).is_file():
            assert digest(archive+"/"+path)==expected,path
for pr in SCRIPTS:
    base = f"sources/{pr}/"
    assert git_blob(base+"base_replay.py")==deps["shared_base_blob"]
    assert digest(base+"base_replay.py")==deps["shared_base_sha256"]
    for line in read(base+"SHA256SUMS").decode().splitlines():
        expected,path=line.split()
        assert digest(base+path)==expected,path
    assert b"".join(read(f"receipts/{pr}-{s}.txt") for s in STAGES)==read(base+"root-receipt.txt")

add = read("index/addendum.md").rstrip()
for f in ("README.md","LATEST.md"):
    head,sep,rest = read("sources/index-787/"+f).partition(b"\n\n")
    assert sep and rest.startswith(b"**Wave 313**")
    assert read("index/"+f)==head+sep+add+sep+rest
for path in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
    assert all(c>=32 or c in (9,10) for c in read(path)),path
assert b"\\lfloor2X" in read("README.md")
assert load("sources/index-787/audit.json")["priority_prs"]==[356,367,693,*range(765,775)]
for n in (314,315):
    path = f"/followup-dependencies-{n}.json"
    assert read("index"+path)==read("sources/wave-315/index"+path)
follow = load("index/followup-dependencies-316.json")
assert follow["previous"]=="followup-dependencies-315.json" and follow["not_git_ancestry"]
assert follow["verified"]=={k:deps["heads"][k] for k in SCRIPTS}

cert = load("index/certificates.json")
assert cert["heads"]==follow["verified"] and cert["frozen_main"]==deps["frozen_main"]
assert cert["denominator"]=="floor(2X)-floor(X)" and cert["exponent_unit"]==2**50
assert cert["probability_scale"]==10**18 and cert["tail_scale"]==10**24
assert cert["inherited_head"]==224201585006408 and cert["reserves"]==2
assert set(cert["architecture_only"])=={"1","92"}
front = load("index/best-onsets.json")
previous = load("sources/wave-315/index/best-onsets.json")
assert front["earlier_family"]==previous["earlier_family"]
assert front["earlier_family_frontier"]==[]
assert {L:r for L,r in front["targeted"].items() if L not in ("2","93")}==previous["targeted"]
assert front["architecture_only"]==["1","92","603"] and not front["historical_1700"]["frontier"]
for col in ("safe","physical"):
    for L,r in front["targeted"].items():
        dominated = any(int(J)<=int(L) and t[col]<=r[col] and J!=L
                        for J,t in front["targeted"].items())
        assert r["frontier"] == (not dominated), (L,col)
    for L,cap in front["earlier_family"].items():
        assert any(int(J)<=int(L) and r[col]<cap for J,r in front["targeted"].items())

scan = read("receipts/independent-scan.txt").splitlines()
assert scan[-1].endswith(b"d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a")
for i,(L,depths,P) in enumerate((("2",(21,12),2**49),("93",(23,13),2**50))):
    row = cert["whole_window"][L]
    pr = row["pr"]
    assert row["retained_depths"]==dict(zip(("5","17"),depths))
    assert row["terminal_projection"]==P and row["posterior_anchor_breakpoint"]==2**50
    assert row["Z"]>=P>2**24
    stage = lambda s:read(f"receipts/{pr}-{s}.txt").decode().splitlines()[1:]
    assert row["directed_tail"]==[int(r.split()[-1]) for r in stage("tail")]
    assert max(row["directed_tail"])+1==row["paid_tail"]
    assert row["direct_signed"]==list(literal_eval(stage("low")[0].split(maxsplit=3)[-1]))
    assert list(map(int,scan[i+2].split()))==[2**28,7313707,int(L),*row["direct_signed"]]
    for j,(col,line) in enumerate(zip(("safe","physical"),stage("scalar"))):
        left,right=line.split(" [")
        assert list(map(int,left.split()[-2:]))==[row["paid_tail"],row["payment"][j]]
        assert row["ceilings"][col]==literal_eval("["+right.split("]")[0]+"]")
        assert int(right.split()[-1])==row[col]==cert["inherited_head"]+row["payment"][j]+2
        assert front["targeted"][L][col]==row[col]

runs=[]
if "--quick" not in sys.argv:
    runs.extend((script,(),read(f"receipts/{label}.txt")) for script,label in (
         ("sources/index-787/verify_index.py","official-index"),
         ("independent_physical.py","independent-physical")))
    runs.extend((f"sources/{pr}/{file}",("sources",stage),read(f"receipts/{pr}-{stage}.txt"))
                for pr,file in SCRIPTS.items() for stage in ("guards","tail","scalar"))
if "--full" in sys.argv:
    runs.extend((f"sources/{pr}/{file}",("sources","low"),read(f"receipts/{pr}-low.txt"))
                for pr,file in SCRIPTS.items())
    runs.append(("independent_scan.py",(),read("receipts/independent-scan.txt")))
with ThreadPoolExecutor(max_workers=5) as pool:
    for receipt in pool.map(run,runs):
        sys.stdout.buffer.write(receipt)
print("Wave 316 seal verified",len(manifest),"files")
