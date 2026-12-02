"""Verify the Wave 315 manifest, original official ledger and exact certificates."""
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
assert deps["heads"]["2481"]=="cb97c0bcad5ef1eb648716b5a598ddcf295d48dd"
assert deps["heads"]["2482"]=="061d6fa9b7daa7d2c044ad7f30ebdeddadfd8775"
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
    assert sep and rest.startswith(b"**Wave 313**")
    assert read("index/"+f)==h+sep+add+sep+rest
    assert all(c>=32 or c in (9,10) for c in read("index/"+f))
assert load("sources/index-787/audit.json")["priority_prs"]==[356,367,693,*range(765,775)]
prior="followup-dependencies-314.json"
assert read("index/"+prior)==read("sources/wave-314/"+prior)
new=load("index/followup-dependencies-315.json")
assert new["previous"]==prior and new["not_git_ancestry"]
assert new["verified"]=={k:deps["heads"][k] for k in ("2481","2482")}
cert=load("index/certificates.json")
assert cert["heads"]==new["verified"] and cert["frozen_main"]==deps["frozen_main"]
assert cert["probability_scale"]==10**18 and cert["tail_scale"]==10**24
assert cert["denominator"]=="floor(2X)-floor(X)" and cert["exponent_unit"]==2**50
assert cert["H91"]["open"]==["isolated rational points"]
assert cert["H91"]["combined_excluded"]==[[3,3],[3,4]]
front=load("index/best-onsets.json")
older=load("sources/wave-314/best-onsets.json")
assert front["earlier_family"]==older["earlier_family"]=={
    str(2**(int(r[0])-50)):int(r[-1])
    for r in (s.split() for s in read("sources/antecedents/wave-292-exact-family.txt").decode().splitlines()[:4])}
assert front["earlier_family_frontier"]==["128","256","512"]
assert front["architecture_only"]==["603"] and "603" not in cert["whole_window"]
assert cert["603_architecture"]["strict_excess_lower"]==64985604126676
assert cert["prior_joint"]==load("sources/wave-314/certificates.json")["whole_window"]
assert {L:r for L,r in front["targeted"].items() if L!="604"}==older["targeted"]
cert604=cert["whole_window"]["604"]
for k in ("safe","physical"):
    assert front["targeted"]["604"][k]==cert604[k]
    assert older["earlier_family"]["1024"]>cert604[k]>older["targeted"]["1500"][k]>older["targeted"]["1700"][k]

stages={s:read("receipts/2481-"+s+".txt") for s in ("guards","tail","low","scalars")}
assert b"".join(stages.values())==read("sources/2481/root-receipt.txt")
tails=[int(t.split()[-1][:-1]) for t in stages["tail"].decode().splitlines()]
assert tails==cert604["directed_tail"] and max(tails)+1==cert604["paid_tail"]
assert cert604["retained_depths"]=={"5":24,"17":14}
for i,line in enumerate(stages["scalars"].decode().splitlines()):
    moment=cert["moment_order"][i].split()[0]
    fields=line.split()
    assert int(fields[2])==cert604["paid_tail"] and int(fields[3])==cert604["payment"][i]
    assert int(fields[-1])==cert604[moment]==224201585006408+cert604["payment"][i]+2
scan=read("receipts/independent-scan.txt").splitlines()
assert scan[-1].endswith(b"d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a")
_,count,L,a,b=map(int,scan[2].split())
assert L==604 and count==7313707 and [a,b]==cert604["direct_signed"]
assert all(c>=32 or c in (9,10) for c in read("README.md"))

rows=[]
if "--quick" not in sys.argv:
    rows=[
        (script,(),read("receipts/"+receipt+".txt"))
        for script,receipt in (("sources/index-787/verify_index.py","official-index"),
            ("independent_guard.py","independent-guard"),("independent_h91.py","independent-h91"),
            ("sources/2482/verify_square_K.py","2482-square"),
            ("sources/2482/verify_nonsquare_K.py","2482-nonsquare"))
    ]
    rows.extend(("sources/2481/replay604.py",("sources",s),stages[s])
                for s in ("guards","tail","scalars"))
if "--full" in sys.argv:
    rows.extend([
        ("sources/2481/replay604.py",("sources","low"),stages["low"]),
        ("independent_scan.py",(),read("receipts/independent-scan.txt"))
    ])
with ThreadPoolExecutor(max_workers=5) as pool:
    for stdout in pool.map(run,rows):
        sys.stdout.write(stdout)
print("Wave 315 seal verified",len(manifest),"files")
