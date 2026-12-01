"""Verify the independent Wave 286 audit and its exact replay receipt."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--full", action="store_true")
args = parser.parse_args()
manifest_path = root/"manifest.json"
manifest = json.loads(manifest_path.read_bytes())
present = {str(p.relative_to(root)) for p in root.rglob("*")
           if p.is_file() and p != manifest_path}
assert set(manifest) == present
for rel, digest in manifest.items():
    assert sha256((root/rel).read_bytes()).hexdigest() == digest, rel
scope = json.loads((root/"scope.json").read_bytes())
assert scope["wave"] == 286 and not scope["remote_writes"]
s65 = scope["conditional_s65"]
assert s65["hypothesis"] == "B_Q<=1886/10^18"
assert s65["benchmark_ticks"]-s65["payment_ticks_at_hypothesis"] == 518
assert s65["verified_coarse_upper"] == "4932686801/10^24"
assert scope["inherited"]["earliest_verified"]["s"] == 66
print(f"PASS {len(manifest)} Wave 286 file seals", flush=True)
if args.full:
    out = subprocess.check_output([sys.executable,"-I","-B","independent.py","--coarse"],cwd=root)
    assert out == (root/"receipts/independent.txt").read_bytes()
    print("PASS joint local table, two scalar gates and two complete coarse-tail replays", flush=True)
