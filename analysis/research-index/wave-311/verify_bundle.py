"""Verify exact Wave 311 sources, projections, invoices and both full scans."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
s=root/"sources"
r=root/"receipts"
arg=ArgumentParser()
arg.add_argument("--full",action="store_true")
args=arg.parse_args()
p=root/"manifest.json"
m=json.loads(p.read_bytes())
assert set(m)=={str(x.relative_to(root)) for x in root.rglob("*") if x.is_file() and x!=p}
for name,digest in m.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name

def blob(p):
    data=p.read_bytes()
    return sha1(f"blob {len(data)}\0".encode()+data).hexdigest()

for row in json.loads((root/"indices"/"blobs.json").read_bytes()):
    f=s/str(row["pr"])/Path(row["path"]).name
    assert blob(f)==row["sha"],f
meta=json.loads((root/"indices"/"dependencies.json").read_bytes())
for row in meta["archive_blobs"]:
    f=s/"index-readback"/row["path"]
    assert blob(f)==row["git_blob"],f
p=s/"wave-309"
prior=json.loads((p/"manifest.json").read_bytes())
assert prior==json.loads((s/"index-readback/wave-309/manifest.json").read_bytes())
for f in p.rglob("*"):
    if f.is_file() and f.name!="manifest.json":
        assert sha256(f.read_bytes()).hexdigest()==prior[str(f.relative_to(p))],f

upstream=s/"2464"
assert (r/"2464-low.txt").read_bytes()+(r/"2464-invoice.txt").read_bytes()==(
    upstream/"root-receipt.txt").read_bytes()
out=(r/"2464-invoice.txt").read_text().split()
high=(r/"controls.txt").read_text().splitlines()[-1].split()
assert out[:4]==["caps_finite_K42_lt_277_over_1000","61","2620000000","1016160723"]
assert "497946405," in out and out[-1]=="224202601167133"
assert high[3]=="943860007" and "425645689," in high
assert int(out[3])-int(high[3])==72300716
scan=(r/"independent-scan.txt").read_text().splitlines()
assert scan[0]=="certified low block 72300716"
assert "1977401 first and last 35803 67108859" in scan[1]
assert scan[-1]=="degree payment ceilings [725528, 44226059, 22962095, 4148869, 238166]"

def verify(job):
    argv,name=job
    result=subprocess.check_output([sys.executable,"-IB",*map(str,argv)],cwd=root)
    assert result==(r/name).read_bytes(),name

with ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(verify,[
        ([upstream/"invoice.py",p],"2464-invoice.txt"),
        ([root/"controls.py","--high"],"controls.txt"),
    ]))
print(f"PASS {len(m)} byte hashes, both exact scalers, separated high and low charges and reserve controls",flush=True)
if args.full:
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify,[
            ([upstream/"low_degree.py"],"2464-low.txt"),
            ([root/"independent_scan.py"],"independent-scan.txt"),
        ]))
    print("PASS both order scans with 1,977,401 fresh inert primes and 72,300,716 low ticks")
