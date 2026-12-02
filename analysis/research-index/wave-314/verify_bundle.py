"""Verify Wave 314 and replay each exact certificate from the archived inputs."""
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
    script,args,expected=row
    r=subprocess.run([sys.executable,"-IB",script,*args],check=True,cwd=ROOT,
                     capture_output=True)
    assert not r.stderr,(script,args,r.stderr)
    assert r.stdout==expected,(script,args,r.stdout)
    return r.stdout.decode()

manifest=load("manifest.json")
files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
       and p.name!=".git" and "__pycache__" not in p.parts and p!=ROOT/"manifest.json"}
assert set(manifest)==files,(set(manifest)-files,files-set(manifest))
for path,expected in manifest.items():
    assert digest(path)==expected,path
deps=load("indices/dependencies.json")
assert deps["frozen_main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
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
    assert sep and rest.startswith(b"**Wave 312**")
    assert read("index/"+f)==h+sep+add+sep+rest
    assert all(c>=32 or c in (9,10) for c in read("index/"+f))
assert load("sources/index-787/audit.json")["priority_prs"]==[356,367,693,*range(765,775)]
new=load("index/followup-dependencies-314.json")
assert new["previous"]=="followup-dependencies-313.json" and new["not_git_ancestry"]
assert new["verified"]=={k:deps["heads"][k] for k in ("2478","2479")}
assert read("index/followup-dependencies-313.json")==read("sources/wave-313/followup-dependencies-313.json")
cert=load("index/certificates.json")
assert cert["heads"]==new["verified"] and cert["frozen_main"]==deps["frozen_main"]
assert cert["probability_scale"]==10**18 and cert["tail_scale"]==10**24
assert cert["denominator"]=="floor(2X)-floor(X)" and cert["exponent_unit"]==2**50
assert cert["H91"]["open"]==["genus five for (3,4)","isolated rational points"]
front=load("index/best-onsets.json")
earlier=load("sources/wave-313/best-onsets.json")
assert front["earlier_family"]==earlier["earlier_family"]=={
    str(2**(int(r[0])-50)):int(r[-1])
    for r in (s.split() for s in read("sources/antecedents/wave-292-exact-family.txt").decode().splitlines()[:4])}
assert front["historical_1700"]==earlier["targeted"]["1700"]
for k in ("safe","physical"):
    assert all(front["targeted"][str(a)][k]>front["targeted"][str(b)][k]
               for a,b in ((1500,1550),(1550,1650),(1650,1700),(1700,2048)))
    assert front["historical_1700"][k]>front["targeted"]["1700"][k]

full=read("receipts/2478-full-1500.txt")
full_lines=full.splitlines(True)
assert len(full_lines)==12
parts={1500:{"guards":b"".join(full_lines[:7]),
             "tail":full_lines[0]+b"".join(full_lines[7:9]),
             "scalar":full_lines[0]+b"".join(full_lines[10:])}}
for L in (1550,1650,1700):
    parts[L]={s:read(f"receipts/2478-{s}-{L}.txt") for s in ("guards","tail","scalar")}
scan=read("receipts/independent-scan.txt").splitlines(True)
assert scan[-1].strip().endswith(b"d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a")
root=read("sources/2478/root-receipt.txt")
assembled=scan[0]+b"".join(scan[2:6])+b"".join(
    parts[L][s] for L in (1700,1650,1550,1500) for s in ("guards","scalar","tail"))
assert assembled==root
for L,row in cert["whole_window"].items():
    p=parts[int(L)]
    assert [int(line.split()[-1]) for line in p["tail"].decode().splitlines()[1:]]==row["directed_tail"]
    assert row["paid_tail"]==max(row["directed_tail"])+1
    for k,line in enumerate(p["scalar"].decode().splitlines()[1:]):
        col=cert["moment_order"][k].split()[0]
        fields=line.split()
        assert int(fields[2])==row["paid_tail"]
        assert int(fields[3])==row["payment"][k]
        assert int(fields[-1])==row[col]==224201585006408+row["payment"][k]+2
        assert row[col]==front["targeted"][L][col]
for line in scan[2:6]:
    _,count,L,a,b=map(int,line.split())
    assert count==7313707 and [a,b]==cert["whole_window"][str(L)]["low_signed"]
assert full_lines[9]==b"direct low 1500 (171936356, 110832437)\n"
assert all(c>=32 or c in (9,10) for c in read("README.md"))

rows=[]
if "--quick" not in sys.argv:
    rows=[
        (script,(),read("receipts/"+receipt+".txt"))
        for script,receipt in (("sources/index-787/verify_index.py","official-index"),
            ("independent_tail.py","independent-tail"),("independent_h91.py","independent-h91"),
            ("sources/2479/verify.py","2479"))
    ]
    rows.extend(("sources/2478/replay.py",("sources",str(L),"joint",stage),expected)
                for L,part in parts.items() if L!=1500 or "--full" not in sys.argv
                for stage,expected in part.items())
if "--full" in sys.argv:
    rows.extend([
        ("sources/2478/replay.py",("sources","1500","joint"),full),
        ("independent_scan.py",(),read("receipts/independent-scan.txt"))
    ])
with ThreadPoolExecutor(max_workers=5) as pool:
    for stdout in pool.map(run,rows):
        sys.stdout.write(stdout)
print("Wave 314 seal verified",len(manifest),"files")
