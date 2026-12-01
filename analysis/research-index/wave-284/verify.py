"""Verify all Wave 284 seals and replay the exact physical and scalar proofs."""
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
assert json.loads((root/"scope.json").read_bytes())["parity"]["payment"]==685620850
print(f"PASS {len(manifest)} Wave 284 file seals",flush=True)
if args.full:
    def stable(data):
        return [line for line in data.splitlines() if not line.startswith(b"elapsed_seconds ")]
    for script in ("physical","scalar"):
        output=subprocess.check_output([sys.executable,"-I","-B",script+".py"],cwd=root)
        assert stable(output)==stable((root/"receipts"/(script+".txt")).read_bytes())
        print(f"PASS {script} exact receipt",flush=True)

