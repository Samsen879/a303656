"""Verify the Wave 285 artifact seals and replay the independent controls."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("--full",action="store_true")
args=parser.parse_args()
manifest=json.loads((root/"manifest.json").read_bytes())
files={str(f.relative_to(root)) for f in root.rglob("*")
       if f.is_file() and f!=root/"manifest.json"}
assert set(manifest)==files
for rel,value in manifest.items():
    assert sha256((root/rel).read_bytes()).hexdigest()==value,rel
scope=json.loads((root/"scope.json").read_bytes())
assert scope["wave"]==285 and scope["crowded"]["all_retained_frequencies"]
assert scope["inherited"]["earliest"]["strict_ppm"]=="224.202270627260"
print(f"PASS {len(manifest)} Wave 285 file seals",flush=True)
if args.full:
    out=subprocess.check_output([sys.executable,"-I","-B","independent.py"],cwd=root)
    assert out==(root/"receipts/independent.txt").read_bytes()
    print("PASS independent centered coefficient, native coordinates and aperture receipt",flush=True)

