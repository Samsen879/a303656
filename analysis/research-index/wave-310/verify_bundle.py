"""Authenticate the Wave 310 sources and verify every exact local replay."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
sources=root/"sources"
receipts=root/"receipts"
manifest_file=root/"manifest.json"
expected=json.loads(manifest_file.read_bytes())
assert set(expected)=={str(p.relative_to(root)) for p in root.rglob("*")
                       if p.is_file() and p!=manifest_file}
for p,h in expected.items():
    assert sha256((root/p).read_bytes()).hexdigest()==h,p

for row in json.loads((root/"indices/blobs.json").read_bytes()):
    p=sources/str(row["pr"])/Path(row["path"]).name
    b=p.read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["sha"],p
prior=sources/"prior/wave-309"
prior_manifest=json.loads((prior/"manifest.json").read_bytes())
for p in prior.rglob("*"):
    if p.is_file() and p.name!="manifest.json":
        assert sha256(p.read_bytes()).hexdigest()==prior_manifest[str(p.relative_to(prior))]

assert (receipts/"2463.txt").read_bytes()==(sources/"2463/root-receipt.txt").read_bytes()
ext=(receipts/"2461-exterior.txt").read_text()
inter=(receipts/"2461-interior.txt").read_text()
assert "Exterior: "+ext+inter==(sources/"2461/receipt.txt").read_text()
ind=(receipts/"independent.txt").read_text().splitlines()
assert "exact original-X signed tangent recheck [76, 76] and widened count 3^45660-1" in ind
assert ind[-1]=="independent product-row determinant equality"

def compare(job):
    script,ref=job
    data=subprocess.check_output([sys.executable,"-IB",str(script)],cwd=root)
    assert data==ref.read_bytes(),ref

with ThreadPoolExecutor(max_workers=3) as ex:
    list(ex.map(compare,[
        (sources/"2463/verify.py",receipts/"2463.txt"),
        (sources/"2461/replay_exterior.py",receipts/"2461-exterior.txt"),
        (sources/"2461/replay_interior.py",receipts/"2461-interior.txt"),
        (root/"independent.py",receipts/"independent.txt"),
    ]))
print(f"PASS {len(expected)} file hashes, 152 signed tangent bands, three determinant ceilings and literal Q4 local/completion controls")
