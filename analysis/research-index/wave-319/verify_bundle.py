"""Check the immutable Wave 319 audit, and optionally rerun exact finite receipts."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={"2497":"4dd12dc9239c8381bb9f3cba937588c7b59abaeb",
       "2500":"bde6eb07ce02bb04887647ca30bbb76cc839d699",
       "2499":"1740be5f81c5ea919a38d8b7611e7f93dc769c1f"}


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(path):
    return sha256(read(path)).hexdigest()


def blob(path):
    content=read(path)
    return sha1(f"blob {len(content)}".encode()+b"\0"+content).hexdigest()


def run(job):
    cwd,s,r=job
    got=subprocess.run([sys.executable,"-IB",s],cwd=ROOT/cwd,check=True,capture_output=True)
    assert not got.stderr,(s,got.stderr)
    assert got.stdout==read(f"receipts/{r}.txt"),(s,got.stdout)
    return got.stdout


manifest=load("manifest.json")
paths={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
       if p.is_file() and p.name!=".git" and "__pycache__" not in p.parts
       and p!=ROOT/"manifest.json"}
assert paths==set(manifest),(paths-set(manifest),set(manifest)-paths)
for p,sha in manifest.items():
    assert digest(p)==sha,p
rows=load("indices/readback.json")
assert [r["number"] for r in rows]==[2497,2500,2499,787,2430,2461]
assert all(r["base_sha"]==MAIN for r in rows)
assert {str(r["number"]):r["head_sha"] for r in rows[:3]}==HEADS
assert rows[3]["head_sha"]=="d5c04951c3554db1c0ad0b34d3eeff3418676ccc"
pins=load("indices/blobs.json")
assert len(pins)==30
for pin in pins:
    assert pin["ref"]==HEADS[str(pin["pr"])]
    assert blob(pin["file"])==pin["blob"] and digest(pin["file"])==pin["sha256"]
for p,r in load("indices/antecedent-pins.json").items():
    assert blob(p)==r["git_blob"] and digest(p)==r["sha256"]
prefix="sources/wave-318/"
for p,sha in load(prefix+"manifest.json").items():
    if (ROOT/prefix/p).is_file():
        assert digest(prefix+p)==sha,p
for pr in HEADS:
    path=f"sources/{pr}/"
    for line in read(path+"SHA256SUMS").decode().splitlines():
        expect,sub=line.split()
        assert digest(path+sub)==expect,(pr,sub)
for l in read("sources/2499/ROOT_SHA256SUMS").decode().splitlines():
    expect,p=l.split()
    assert digest("sources/2499/"+p)==expect,p
arch=load("indices/native-archive.json")
assert arch["sha256"]=="77a522447f43023a17037072d6ce236bfe4fc7f7e658fe981091d8b24ed2cea2"
assert set(arch["verified_equal"])=={"axes.json","verify_axes.py","compact_stock.txt","compact_origin_certificate.py"}
for p,sha in arch["verified_equal"].items():
    assert digest("sources/2499/"+p)==sha
for path in ("README.md","index/README.md","index/LATEST.md"):
    assert all(c>=32 or c in (9,10) for c in read(path)),path
for f in ("README.md","LATEST.md"):
    h,s,r=read(prefix+"index/"+f).partition(b"\n\n")
    assert s and r.startswith(b"**Wave 318.**")
    assert read("index/"+f)==h+s+read("index/addendum.md").rstrip()+s+r
for p in ("best-onsets.md","best-onsets.json",*(f"followup-dependencies-{i}.json" for i in range(314,319))):
    assert read("index/"+p)==read(prefix+"index/"+p)
assert load("sources/index-787/audit.json")["priority_prs"]==[356,367,693,*range(765,775)]

cert=load("index/certificates.json")
dep=load("index/followup-dependencies-319.json")
assert cert["heads"]==dep["verified_heads"]==HEADS
assert cert["main"]==dep["main"]==MAIN and not cert["best_onsets_changed"]
assert dep["preceding_local_seal"]=="b7241725be9840c7c458a6be6eaa72e2d0a20a75"
assert cert["2497"]["open"]==["genus-four (2,1) x-poles","isolated rational w1"]
assert cert["2500"]["phases"]==[73,181] and cert["2500"]["controls_per_phase"]==60
assert cert["2499"]["finite_lower_actions_each"]==26364 and cert["2499"]["finite_precision"]==4
assert sum(cert["2499"]["bins"])==26364 and cert["2499"]["square_only_control_each"]==2

rec=lambda n:read("receipts/"+n+".txt")
assert rec("2497")==read("sources/2497/ROOT_REPLAY.txt")
assert rec("2499")==read("sources/2499/ROOT_REPLAY.txt")
assert b"".join(rec("2499-combined").splitlines(keepends=True)[4:])==rec("2499")
got=rec("2499").splitlines()
assert [int(line.split()[1]) for line in got if line.startswith(b"LOCAL13_GRAPH ")]==cert["2499"]["anchors"]
assert all(line.split()[2]==b"2" for line in got if line.startswith(b"LOCAL13_SQUARE_ONLY "))
assert got[-1].decode().split()[-1]==cert["2499"]["replay_sha256"]
z=rec("2500-zero-mode-replay_zero")
c=rec("2500-zero-mode-check_short")
assert z+c==read("sources/2500/ROOT_REPLAY.txt")
assert c+z==read("sources/2500/zero-mode/REPLAY.txt")
for r,p in (("replay","REPLAY.txt"),("annex-replay_slopes","annex/REPLAY.txt"),
            ("annex-replay_fourier","annex/FOURIER-REPLAY.txt")):
    assert rec("2500-"+r)==read("sources/2500/"+p)
assert b"60 native exact zero-mode grid/endpoint controls per phase passed" in z
i=rec("independent").splitlines()
assert i[1:4]==[b"unramified chart degree 1 co-pole 2 nonshared 1",
               b"unramified chart degree 2 co-pole 0 nonshared 0",
               b"unramified chart degree 3 co-pole 0 nonshared 0"]
assert b"13^8" in i[-1]

if "--run" in sys.argv:
    cmds=[(".","sources/index-787/verify_index.py","official-index"),
          (".","independent.py","independent"),
          ("sources/2497","verify.py","2497"),
          ("sources/2499","verify_linked_slopes_13adic.py","2499")]
    for src in ("replay.py","annex/replay_slopes.py","annex/replay_fourier.py","zero-mode/check_short.py","zero-mode/replay_zero.py"):
        cmds.append(("sources/2500",src,"2500-"+src[:-3].replace("/","-")))
    with ThreadPoolExecutor(max_workers=6) as pool:
        for got in pool.map(run,cmds):
            sys.stdout.buffer.write(got)
print("Wave 319 seal verified",len(manifest),"files")
