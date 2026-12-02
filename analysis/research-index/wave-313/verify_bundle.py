"""Verify Wave 313 evidence and the local #787 overlay from immutable files."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
def read(path):
    return (ROOT/path).read_bytes()

def load(path):
    return json.loads(read(path))

def digest(path):
    return sha256(read(path)).hexdigest()

def git_blob(path):
    raw=read(path)
    return sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()

def run(row):
    script,args,receipt=row
    result=subprocess.run([sys.executable,"-IB",script,*args],check=True,cwd=ROOT,
                          capture_output=True)
    assert not result.stderr,(script,result.stderr)
    assert result.stdout==read(receipt),(script,args,result.stdout)
    return result.stdout.decode()

m=load("manifest.json")
files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
       and p.name!=".git" and "__pycache__" not in p.parts and p!=ROOT/"manifest.json"}
assert set(m)==files,(set(m)-files,files-set(m))
for path,expected in m.items():
    assert digest(path)==expected,path
deps=load("indices/dependencies.json")
assert deps["frozen_main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
assert deps["heads"]["2471"]=="5f6bea481e55b672afe5d4f53107ffa1e69c2f06"
assert deps["heads"]["2472"]=="ddf68e5b9bb6ab4c47325ad73d6ac65d0612da73"
for row in load("indices/blobs.json"):
    assert row["ref"]==deps["heads"][str(row["pr"])]
    assert git_blob(row["file"])==row["sha"],row["file"]
for group in ("official_blob_pins","antecedent_blobs"):
    for path,expected in deps[group].items():
        assert git_blob(path)==expected,path
for path,expected in deps["archive_sha256"].items():
    assert digest(path)==expected,path
arch="sources/wave-309"
for path,expected in load(arch+"/manifest.json").items():
    assert digest(arch+"/"+path)==expected,path

add=read("index/addendum.md").rstrip()
for f in ("README.md","LATEST.md"):
    h,sep,rest=read("sources/index-787/"+f).partition(b"\n\n")
    assert sep and rest.startswith(b"Wave 311")
    assert read("index/"+f)==h+sep+add+sep+rest
    assert all(c>=32 or c in (9,10) for c in read("index/"+f))
old=load("sources/index-787/audit.json")
assert old["priority_prs"]==[356,367,693,*range(765,775)]
f=load("index/best-onsets.json")
assert f["exponent_unit"]==2**50 and f["probability_scale"]==10**18
assert f["denominator"]=="floor(2X)-floor(X)"
assert f["frozen_main"]==deps["frozen_main"]
assert f["earlier_family"]=={str(2**(int(r[0])-50)):int(r[-1])
       for r in (s.split() for s in read("sources/antecedents/wave-292-exact-family.txt").decode().splitlines()[:4])}
assert "1500" in f["pending"] and "1500" not in f["targeted"]
latest=load("index/followup-dependencies-313.json")
assert latest["previous"]=="followup-dependencies-312.json" and latest["not_git_ancestry"]
assert latest["scope"]["2472"]=="exact combined character only"
assert latest["verified"]=={k:deps["heads"][k] for k in ("2471","2472")}
older=load("index/followup-dependencies-312.json")
assert older["previous"]=="followup-dependencies-311.json"
assert older["verified"]=={k:deps["heads"][k] for k in ("2465","2466")}
caps=f["targeted"]
for column in ("safe","physical"):
    assert caps["2048"][column]<caps["1750"][column]<caps["1700"][column]
    assert caps["1750"][column]<caps["1850"][column]
assert caps["1850"]["physical"]-caps["1700"]["physical"]==39251

ordered=["2471-scan","2471-invoice","2471-tail-1750-a","2471-tail-1750-p",
         "2471-tail-1700-a","2471-tail-1700-p"]
assert b"".join(read("receipts/"+x+".txt") for x in ordered)==read("sources/2471/root-receipt.txt")
lines=read("receipts/2471-invoice.txt").decode().splitlines()
for line,(L,column) in zip(lines,((1750,"safe"),(1750,"physical"),(1700,"safe"),(1700,"physical"))):
    assert int(line.split()[-1])==caps[str(L)][column]
assert read("receipts/independent-scan.txt").decode().splitlines()[-1].endswith(
    "d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a")
assert all(c>=32 or c in (9,10) for c in read("README.md"))

rows=[]
if "--quick" not in sys.argv:
    rows=[
        ("sources/index-787/verify_index.py",(),"receipts/official-index.txt"),
        ("sources/2471/guards.py",(),"receipts/2471-guards.txt"),
        ("independent_tail.py",(),"receipts/independent-tail.txt"),
        ("sources/2472/verify.py",(),"receipts/2472.txt"),
        ("independent_character.py",(),"receipts/independent-character-final.txt"),
        ("sources/2471/invoice.py",(arch,),"receipts/2471-invoice.txt"),
    ]+[
        ("sources/2471/two_clock_tail.py",(mode,str(L),arch),
         f"receipts/2471-tail-{L}-{mode}.txt")
        for L in (1750,1700) for mode in ("a","p")
    ]
if "--full" in sys.argv:
    rows.extend([("sources/2471/low_degree.py",(),"receipts/2471-scan.txt"),
                 ("independent_scan.py",(),"receipts/independent-scan.txt")])
with ThreadPoolExecutor(max_workers=5) as pool:
    for output in pool.map(run,rows):
        sys.stdout.write(output)
print("Wave 313 seal verified",len(m),"files")
