"""Verify Wave 281 seals and optionally reproduce every exact receipt."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

P=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("--full",action="store_true")
args=parser.parse_args()
manifest=json.loads((P/"manifest.json").read_bytes())
files={str(f.relative_to(P)) for f in P.rglob("*")
       if f.is_file() and f!=P/"manifest.json"}
assert set(manifest)==files
for rel,digest in manifest.items():
    assert sha256((P/rel).read_bytes()).hexdigest()==digest,rel
pins=json.loads((P/"source-map.json").read_bytes())
heads={2341:"02375213fdf29c98b6a377e68ec123abc017d367",
       2346:"89f5c7c5b79757626c8f3c776db6534e0119f6dd"}
for rel,pin in pins.items():
    raw=(P/rel).read_bytes()
    assert pin["head"]==heads[int(rel.split("/")[1])]
    assert sha256(raw).hexdigest()==pin["sha256"],rel
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==pin["git_blob"],rel
print(f"PASS {len(manifest)} file seals, {len(pins)} Git blob pins",flush=True)
if args.full:
    for p,receipt in (("sources/2341/verify_p4_minimal.py","2341.txt"),
                      ("sources/2346/replay.py","2346.txt"),
                      ("independent.py","independent.txt")):
        output=subprocess.check_output([sys.executable,"-I","-B",p],cwd=P)
        assert output==(P/"receipts"/receipt).read_bytes(),receipt
        print(f"PASS {receipt}",flush=True)

