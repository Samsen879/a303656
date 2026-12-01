"""Authenticate and replay the immutable Wave 307 sources and receipts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--direct", action="store_true")
args = parser.parse_args()
manifest_file = root/"manifest.json"
manifest = json.loads(manifest_file.read_bytes())
assert set(manifest) == {str(p.relative_to(root)) for p in root.rglob("*")
                         if p.is_file() and p != manifest_file}
for p,expected in manifest.items():
    assert sha256((root/p).read_bytes()).hexdigest()==expected,p

paths = root/"indices"/"blobs.json"
for row in json.loads(paths.read_bytes()):
    path = root/"sources"/str(row["pr"])/Path(row["path"]).name
    raw = path.read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"],path

receipts = root/"receipts"
dig = "8812c745369e290c20f91b73a2a681fb8aca2967abd9fd16ddd210fa54dd3f5e"
direct = (receipts/"independent-direct.txt").read_text().splitlines()
assert direct[-1]==f"direct modular product: 262264 882 {dig}"
assert direct[:-1]==(receipts/"independent.txt").read_text().splitlines()
expected = ["200540 110581 36731","28 110568 36720","61604 110579 36731","92 110570 36720"]
for size,ops in [(16,17517),(32,11449)]:
    assert (receipts/f"2452-{size}.txt").read_text().splitlines()==[
        *expected,f"gcd 882 {dig} modular multiplications {ops}"
    ]
assert (receipts/"2444.txt").read_bytes()==(root/"sources"/"2444"/"root-receipt.txt").read_bytes()


def check(job):
    invocation,receipt = job
    actual = subprocess.check_output([sys.executable,"-IB",*map(str,invocation)],cwd=root)
    assert actual==(receipts/receipt).read_bytes(),receipt


def compile_gmp(src,out):
    subprocess.run(["c++","-O2","-std=c++17",str(src),"-lgmpxx","-lgmp","-o",str(out)],
                   check=True,cwd=root)


with TemporaryDirectory() as tmp:
    exe=Path(tmp)/"aggregate"
    compile_gmp(root/"sources"/"2452"/"aggregate.cpp",exe)
    jobs=[
        ([root/"sources"/"2452"/"verify.py",exe,size],f"2452-{size}.txt") for size in (16,32)
    ]+[
        ([root/"sources"/"2452"/"masked_crosscheck.py"],"2452-masked.txt"),
        ([root/"sources"/"2453"/"verify.py"],"2453.txt"),
        ([root/"sources"/"2444"/"replay.py"],"2444.txt"),
        ([root/"independent.py"],"independent.txt")
    ]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(check,jobs))
    print(f"PASS {len(manifest)} hashes, both aggregate sizes, masked and rational controls",flush=True)
    if args.direct:
        direct_exe=Path(tmp)/"direct"
        compile_gmp(root/"direct.cpp",direct_exe)
        check(([root/"independent.py","--direct",direct_exe],"independent-direct.txt"))
        print("PASS independent direct product of all 262264 normalized indices")
