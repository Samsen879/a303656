"""Check the audit without rerunning receipts by default. Use --run to replay."""
from ast import literal_eval
from base64 import b64decode
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
OLD={"2490":"c12df200919262266391639e12c8a817a282f5de",
     "2494":"dc4ccb86df2476b7aa8678b02ce56e85f38f8ebe",
     "2492":"78a96cb214ea2288d38c2da9855f1592b7cf2390"}
NEW={"2490":"4ae6bbf26b0931ebb69f97dd40c19e7ef0f44cc1",
     "2494":"27c3d02b2f092f92af3135e89b62e49ed4288865",
     "2492":"ac90cf8812f6580a39dccd65deb4dd8aa9a80460"}
FROZEN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
STAGES=("guards","tail","low","scalar")
DRIVERS={"2490":"replay_11_1024.py","2494":"replay_1_256.py"}


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def sha(path):
    return sha256(read(path)).hexdigest()


def blob(b):
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def run(args, receipt=None):
    result=subprocess.run(args,cwd=ROOT,capture_output=True,check=True)
    assert not result.stderr,(args,result.stderr)
    if receipt is not None:
        assert result.stdout==read(f"receipts/{receipt}.txt"),args
    return result.stdout


manifest=load("manifest.json")
actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
        if p.is_file() and p.name!=".git" and "__pycache__" not in p.parts
        and p!=ROOT/"manifest.json"}
assert actual==set(manifest),(actual-set(manifest),set(manifest)-actual)
for path,expect in manifest.items():
    assert sha(path)==expect,path

meta=load("indices/readback.json")
assert [r["number"] for r in meta]==[2490,2494,2492,787,2490,2494,2492]
assert all(r["draft"] and r["base_sha"]==FROZEN for r in meta)
assert {str(r["number"]):r["head_sha"] for r in meta[:3]}==OLD
assert {str(r["number"]):r["head_sha"] for r in meta[4:]}==NEW
assert meta[3]["head_sha"]=="6fc8892508a9e0ddcbdb533455989b9d98331dd1"
first={r["path"]:r for r in load("indices/blobs.json")}
rest=load("indices/utf8-readback.json")
assert set(first)=={r["path"] for r in rest} and len(first)==len(rest)==12
for r in rest:
    a=first[r["path"]]
    assert str(a["pr"])==str(r["pr"])
    assert a["ref"]==r["original_ref"]==OLD[str(r["pr"])]
    assert r["ref"]==NEW[str(r["pr"])]
    assert a["was_base64"] and r["byte_identical"] and r["payload"]==a["file"]
    raw=read(a["committed"])
    payload=read(a["file"])
    assert blob(raw)==a["blob"]==r["original_base64_blob"]
    assert b64decode(raw,validate=True)==payload
    assert blob(payload)==r["git_blob"] and sha(a["file"])==a["sha256"]==r["sha256"]
for pr in NEW:
    base=f"sources/{pr}/"
    for line in read(base+"SHA256SUMS").decode().splitlines():
        expected,path=line.split()
        assert sha(base+path)==expected,path
for r in load("indices/analytic-pins.json"):
    assert blob(read(r["file"]))==r["blob"] and sha(r["file"])==r["sha256"]
for wave in ("309","317"):
    a=f"sources/wave-{wave}/"
    for path,expected in load(a+"manifest.json").items():
        if wave=="309" or (ROOT/a/path).is_file():
            assert sha(a+path)==expected,path
for name in ("README.md","LATEST.md"):
    h,s,r=read("sources/wave-317/index/"+name).partition(b"\n\n")
    assert s and r.startswith(b"**Wave 317.**")
    assert read("index/"+name)==h+s+read("index/addendum.md").rstrip()+s+r
for path in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
    assert all(c>=32 or c in (9,10) for c in read(path)),path
assert b"\\lfloor2X" in read("README.md")
assert load("sources/index-787/audit.json")["priority_prs"]==[356,367,693,*range(765,775)]

deps=load("index/followup-dependencies-318.json")
cert=load("index/certificates.json")
prior=load("sources/wave-317/index/best-onsets.json")
front=load("index/best-onsets.json")
assert cert["verified_utf8_heads"]==deps["verified_utf8_heads"]==NEW
assert cert["initial_encoded_heads"]==deps["initial_encoded_heads"]==OLD
assert deps["preceding_local_seal"]=="1ae7cd093ba7c37270143e59182e1497d984dba6"
assert cert["frozen_main"]==deps["frozen_main"]==FROZEN
assert cert["integer_denominator"]=="floor(2X)-floor(X)" and cert["exponent_unit"]==2**50
assert cert["tail_scale"]==10**24 and cert["probability_scale"]==10**18
assert cert["frozen_head_ticks"]==224201585006408 and cert["reserve_ticks"]==2
assert {k:v for k,v in front["targeted"].items() if k not in ("1/256","11/1024")}==prior["targeted"]
for col in ("safe","physical"):
    for L,r in front["targeted"].items():
        hit=any(J!=L and F(J)<=F(L) and t[col]<=r[col] for J,t in front["targeted"].items())
        assert bool(r["frontier"])!=hit,(L,col)
for L,pr,T,depths in (("11/1024","2490",41,(17,10)),("1/256","2494",39,(16,9))):
    rec=lambda s:read(f"receipts/{pr}-{s}.txt")
    assert b"".join(f"\n=== {s} ===\n".encode()+rec(s) for s in STAGES)==read(f"sources/{pr}/ROOT_REPLAY.txt")
    x=cert["whole_window"][L]
    assert [int(line.split()[-1]) for line in rec("tail").splitlines()[1:]]==x["directed_tail"]
    assert list(literal_eval(rec("low").decode().splitlines()[1].split(maxsplit=3)[-1]))==x["direct_signed"]
    assert max(x["directed_tail"])+1==x["paid_tail"]
    assert x["terminal_projection"]==2**T and x["posterior_anchor_breakpoint"]==2**50
    assert x["retained_depths"]==dict(zip(("5","17"),depths))
    for j,(col,line) in enumerate(zip(("safe","physical"),rec("scalar").decode().splitlines()[1:])):
        a,b=line.split(" [")
        assert list(map(int,a.split()[-2:]))==[x["paid_tail"],x["payment"][j]]
        assert literal_eval("["+b.split("]")[0]+"]")==x["outward_rows"][j]
        assert int(b.split()[-1])==x[col]==cert["frozen_head_ticks"]+x["payment"][j]+2==front["targeted"][L][col]
assert [int(line.split()[-1]) for line in read("receipts/uniform-comparator.txt").splitlines()[1:]]==[
     cert["uniform_Euler_comparator"][c] for c in ("safe","physical")]
assert read("sources/2492/ROOT_REPLAY.txt")==read("receipts/2492-gmp.txt")
assert [list(map(int,line.split())) for line in read("receipts/2492-gmp.txt").splitlines()]==[
    [1,16838,1,1],[13,218865,1,1]]
assert "remaining all-top phases" in cert["H91"]["open"]
independent=read("receipts/independent.txt").splitlines()
assert b"independent J 1 16838 1 1" in independent
assert b"independent J 13 218865 1 1" in independent
assert independent[-1].startswith(b"abstract all-top cyclic controls")

if "--run" in sys.argv:
    py=lambda file,*args:[sys.executable,"-IB",file,*args]
    cmds=[(py(f"sources/{pr}/{driver}","sources",s),f"{pr}-{s}")
          for pr,driver in DRIVERS.items() for s in STAGES]
    cmds.append((py("uniform_comparator.py"),"uniform-comparator"))
    with TemporaryDirectory(prefix="a303656-wave318-") as temp:
        p=str(Path(temp,"verify"))
        alt=str(Path(temp,"independent_signed"))
        for src,out in (("sources/2492/verify.cpp",p),("independent_signed.cpp",alt)):
            run(["g++","-O2","-std=c++17",src,"-lgmpxx","-lgmp","-o",out])
        cmds.append(([p],"2492-gmp"))
        cmds.append((py("independent.py",alt),"independent"))
        with ThreadPoolExecutor(max_workers=6) as pool:
            for out in pool.map(lambda pair:run(*pair),cmds):
                sys.stdout.buffer.write(out)
print("Wave 318 seal verified",len(manifest),"files")
