"""Check seals and replay both Wave 283 outward scalar paths."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument("--full",action="store_true")
args=p.parse_args()
manifest=json.loads((root/"manifest.json").read_bytes())
files={str(f.relative_to(root)) for f in root.rglob("*")
       if f.is_file() and f!=root/"manifest.json"}
assert set(manifest)==files
for rel,digest in manifest.items():
    assert sha256((root/rel).read_bytes()).hexdigest()==digest,rel
sc=json.loads((root/"scope.json").read_bytes())
assert sc["s66"]["payment_ticks"]==695459221
assert sc["s66"]["ratio_numerator"]==224202280465631
print(f"PASS {len(manifest)} file seals and split-five scope",flush=True)
if args.full:
    def stable(data):
        return [line for line in data.splitlines() if not line.startswith(b"elapsed_seconds ")]
    output=subprocess.check_output([sys.executable,"-I","-B","independent.py"],cwd=root)
    assert stable(output)==stable((root/"receipts/independent.txt").read_bytes())
    print("PASS independent exact controls and both directed scalar paths",flush=True)

