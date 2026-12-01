"""Verify Wave 204 and optionally rerun its six successful receipts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run

root=Path(__file__).resolve().parent
parser=ArgumentParser(description=__doc__)
parser.add_argument("--full",action="store_true")
args=parser.parse_args()

def read(name):
    return loads((root/name).read_text())

manifest=read("manifest.json")
assert {str(f.relative_to(root)) for f in root.rglob("*") if f.is_file()}==set(manifest)|{"manifest.json"}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name
scope=read("scope.json")
heads={r["number"]:r["head_sha"] for r in scope["audited_heads"]}
heads.update({r["pr"]:r["head"] for r in scope["dependency_heads"]})
sources=read("source-map.json")["sources"]
for row in sources:
    assert heads[row["pr"]]==row["head"]
    b=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
assert len(sources)==20
for a,b in [
    ("1967/h91_crossphase.py","1885/check.py"),
    ("1968/h91_crossphase.py","1885/check.py"),
    ("1970/rank7_theta_trace_corestriction.py","1944/rank7_theta_trace_corestriction.py"),
    ("1970/rank7_theta_binomial_joint.py","1961/genus2_twists.py"),
]:
    assert (root/"sources"/a).read_bytes()==(root/"sources"/b).read_bytes(),(a,b)
ids=read("receipt-index.json")
assert len(ids)==len(set(ids))==6

def one(name):
    r=read(f"receipts/{name}.json")
    assert r["id"]==name and r["exit_code"]==0 and r["wall_seconds"]>0
    expected=[]
    for stream in ("stdout","stderr"):
        row=r[stream]
        b=(root/row["path"]).read_bytes()
        assert sha256(b).hexdigest()==row["sha256"]
        expected.append(b)
    if args.full:
        proc=run(r["argv"],cwd=root/r["cwd"],capture_output=True,timeout=240)
        assert proc.returncode==0 and (proc.stdout,proc.stderr)==tuple(expected),name

with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(one,ids))

r=read("receipts/first-independent-attempt.json")
assert r["exit_code"]==1 and r["id"]=="independent"
for stream in ("stdout","stderr"):
    raw=(root/f"receipts/first-independent-attempt.{stream}").read_bytes()
    assert sha256(raw).hexdigest()==r[stream]["sha256"]
assert len(scope["git_comparisons"])==8
assert all(row["status"]=="diverged" for row in scope["git_comparisons"])
assert b"protected 9/47/e73 checked" in (root/"receipts/h91-regression.stdout").read_bytes()
print(f"Wave 204 PASS: {len(sources)} pinned blobs, {len(ids)} successful receipts"+("; all replayed" if args.full else ""))
