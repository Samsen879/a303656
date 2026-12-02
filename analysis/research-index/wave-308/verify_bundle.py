"""Verify Wave 308 source identities and the physical replay receipts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
receipts=root/"receipts"
sources=root/"sources"
parser=ArgumentParser()
parser.add_argument("--search",action="store_true")
args=parser.parse_args()
manifest_file=root/"manifest.json"
manifest=json.loads(manifest_file.read_bytes())
assert set(manifest)=={str(p.relative_to(root)) for p in root.rglob("*")
                       if p.is_file() and p!=manifest_file}
for p,h in manifest.items():
    assert sha256((root/p).read_bytes()).hexdigest()==h,p

def blob(p):
    raw=p.read_bytes()
    return sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

for row in json.loads((root/"indices"/"blobs.json").read_bytes()):
    p=sources/str(row["pr"])/Path(row["path"]).name
    assert blob(p)==row["sha"],p
for row in json.loads((root/"indices"/"dependencies.json").read_bytes())["supporting_proof_blobs"]:
    p=sources/"proofs"/row["archive"]
    assert blob(p)==row["sha"],p
for wave,name in ((295,"prior_manifest"),(305,"group_manifest")):
    d=sources/"updates"/f"wave-{wave}"
    remote=json.loads((sources/"proofs"/f"{name}.json").read_bytes())
    assert remote==json.loads((d/"manifest.json").read_bytes())
    for rel,h in remote.items():
        target=d/rel
        if wave==305 and not target.exists():
            continue
        assert sha256(target.read_bytes()).hexdigest()==h,target

p=sources/"2457"
for line in (p/"SHA256SUMS").read_text().splitlines():
    h,name=line.split()
    assert sha256((p/name).read_bytes()).hexdigest()==h,name
assert (p/"root-receipt.txt").read_text().splitlines()==[
    line for line in (receipts/"2457-fixtures.txt").read_text().splitlines()
    if line.startswith("PASS ")
]
q=sources/"2454"
assert (q/"root-receipt.txt").read_text().splitlines()[:9]==[
    line for tag in ("scalers","series","atanh")
    for line in (receipts/f"2454-{tag}.txt").read_text().splitlines()
]
assert [
    int(line.split()[-1]) for line in (receipts/"2454-scalers.txt").read_text().splitlines()
]==[224202744834915,224202635363780,224202765088092,224202653929351]

def compare(job):
    argv,receipt=job
    data=subprocess.check_output([sys.executable,"-IB",*map(str,argv)],cwd=root)
    assert data==(receipts/receipt).read_bytes(),receipt

base=sources/"updates"
tail_base=base/"wave-295"/"sources"
jobs=[
    ([q/"guard.py"],"2454-guard.txt"),
    ([q/"replay.py",base],"2454-scalers.txt"),
    ([q/"directed_tail.py",tail_base,"series"],"2454-series.txt"),
    ([q/"directed_tail.py",tail_base,"atanh"],"2454-atanh.txt"),
    ([p/"verify_joint_controls.py"],"2457-fixtures.txt"),
    ([root/"independent.py"],"independent.txt"),
]
with ThreadPoolExecutor(max_workers=3) as ex:
    list(ex.map(compare,jobs))
print(f"PASS {len(manifest)} hashes, both complete-tail meshes, both physical scalers and four literal fixtures",flush=True)
if args.search:
    compare(([root/"search_check.py"],"2457-search.txt"))
    print("PASS seven-anchor bounded search ledger and both first successful anchors")
