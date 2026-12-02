"""Replay and verify all sealed Wave 282 evidence."""
import argparse
from hashlib import sha1, sha256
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
pins=json.loads((root/"source-map.json").read_bytes())
for rel,pin in pins.items():
    raw=(root/rel).read_bytes()
    assert pin["head"]=="a1b996637cd56b0de19fe82d7cece9bebefa1d55"
    assert sha256(raw).hexdigest()==pin["sha256"],rel
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==pin["git_blob"],rel
print(f"PASS {len(manifest)} file seals, {len(pins)} Git blob pins",flush=True)
if args.full:
    for script,name in (("sources/2353/verify.py","2353.txt"),
                        ("independent.py","independent.txt")):
        out=subprocess.check_output([sys.executable,"-I","-B",script],cwd=root)
        assert out==(root/"receipts"/name).read_bytes(),name
        print(f"PASS {name}",flush=True)

