"""Verify Wave 287 byte seals and all exact replay receipts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--full", action="store_true")
args = parser.parse_args()
manifest_path = root/"manifest.json"
sealed = json.loads(manifest_path.read_bytes())
present = {str(p.relative_to(root)) for p in root.rglob("*")
           if p.is_file() and p != manifest_path}
assert set(sealed) == present
for rel,digest in sealed.items():
    assert sha256((root/rel).read_bytes()).hexdigest()==digest,rel
scope = json.loads((root/"scope.json").read_bytes())
assert scope["wave"]==287 and not scope["remote_writes"]
assert scope["all_real_minimum"]=="2^(2^65)"
assert scope["tails_at_1e24"]["ten_supplied"]==1577360025
assert scope["strict_caps_s65"]["ten_split17"]=="224.202242748242"
print(f"PASS {len(sealed)} Wave 287 file seals",flush=True)

def replay(entry):
    script,receipt = entry
    out = subprocess.check_output([sys.executable,"-I","-B",script],cwd=root)
    assert out==(root/"receipts"/receipt).read_bytes(),script
    return script

if args.full:
    jobs = (("replay_candidate.py","candidate.txt"),
            ("independent_tail.py","independent_tail.txt"),
            ("window.py","window.txt"))
    with ThreadPoolExecutor(max_workers=len(jobs)) as pool:
        for script in pool.map(replay,jobs):
            print(f"PASS {script} receipt",flush=True)
