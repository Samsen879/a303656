"""Validate the Wave 296 scope and receipts, with optional fresh complete replays."""
import argparse
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

root=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument("--full",action="store_true")
p.add_argument("--lean",type=Path,help="absolute Lean 4.28.0 binary")
args=p.parse_args()
mf=root/"manifest.json"
m=json.loads(mf.read_bytes())
assert set(m)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p!=mf}
for name,d in m.items():
    assert sha256((root/name).read_bytes()).hexdigest()==d,name
for f in sorted((root/"indices").glob("blob-pins-*.json")):
    for row in json.loads(f.read_bytes()):
        p=root/"sources"/str(row["pr"])/Path(*Path(row["path"]).parts[2:])
        d=p.read_bytes()
        assert sha1(f"blob {len(d)}\0".encode()+d).hexdigest()==row["sha"],p

def receipt(file):
    return (root/"receipts"/file).read_bytes()
def original(pr,file="root-receipt.txt"):
    return (root/"sources"/str(pr)/file).read_bytes()
assert receipt("2411.txt")==original(2411)
assert receipt("2417-local.txt")+receipt("2417-41.txt")==original(2417)
assert receipt("2412-lean.txt")==original(2412,"lean-receipt.txt")
d=receipt("2412.txt").splitlines(keepends=True)
assert d[:2]==d[2:4] and b"".join(d[2:])==original(2412)
stockpart=original(2416).splitlines(keepends=True)
assert stockpart[2] in receipt("independent.txt")
assert b"".join(stockpart[:2]+stockpart[3:])==receipt("2416.txt")
assert b"D13AxisInverse.stockReverse 39 39 % 169" in receipt("lean-negative.raw.txt")
assert b"protected 9/47/e73 checked" in receipt("protected.txt")
assert b"all rational e nonsingular" in receipt("q2-mod29-symbolic.txt")
assert b"PASS universal 64 Lambda^3" in receipt("q2-local-kummer.txt")
raw=root/"sources/Q2-original.zip"
assert sha256(raw.read_bytes()).hexdigest()=="131fc16cf42c6a8ce6734b73a604e47ac0bd7f37081a9278246bcb4220b1c663"
prefix="A303656_Q2_round6/"
with ZipFile(raw) as z:
    a=json.loads(z.read(prefix+"MANIFEST_SHA256.json"))
    assert a["frozen_main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
    for name,d in a["files"].items():
        assert sha256(z.read(prefix+name)).hexdigest()==d,name
    for p in (root/"sources/2417/q2_global").iterdir():
        assert z.read(prefix+"q2_global/"+p.name)==p.read_bytes()
assert len(a["files"])==76

def run(path,expected):
    out=subprocess.check_output([sys.executable,"-IB",path.name],cwd=path.parent)
    assert out==expected,path

print(f"PASS {len(m)} exact source and receipt seals, 76 Q2 source hashes, and all finite result scopes",flush=True)
if args.full:
    for rel,expected in (
        ("independent.py",receipt("independent.txt")),
        ("sources/protected_h91.py",receipt("protected.txt")),
        ("sources/2411/verify.py",original(2411)),
        ("sources/2412/verify_inverse.py",original(2412)),
        ("sources/2416/verify.py",receipt("2416.txt")),
        ("sources/2417/q2_global/uniform_local_classification_check.py",receipt("2417-local.txt")),
        ("sources/2417/q2_global/uniform_41_adic_check.py",receipt("2417-41.txt"))
    ):
        run(root/rel,expected)
    print("PASS full arithmetic replays including exact stock and all bounded terminal cuts",flush=True)
if args.lean:
    exe=str(args.lean.resolve())
    assert subprocess.check_output([exe,"--version"])==receipt("lean-version.txt")
    src=root/"sources/2412/D13AxisInverse.lean"
    assert subprocess.check_output([exe,str(src)])==receipt("2412-lean.txt")
    with TemporaryDirectory() as td:
        dest=Path(td)/"FalseWidth.lean"
        dest.write_text(src.read_text()+"\nexample : (D13AxisInverse.stockReverse 39 39) % 169 ≠ 0 := by decide +kernel\n")
        no=subprocess.run([exe,str(dest)],capture_output=True)
        assert no.returncode!=0 and b"decide" in no.stdout and b"is false" in no.stdout
    print("PASS fresh Lean and rejected sharp-width mutation")
