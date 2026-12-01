"""Verify Wave 211 and optionally rerun its eight successful receipts."""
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
assert len(sources)==24
assert (root/"sources/2014/protected.py").read_bytes()==(root/"sources/1885/check.py").read_bytes()
name="rank7_theta_trace_corestriction.py"
assert (root/"sources/2015"/name).read_bytes().rstrip(b"\n")==(
    root/"sources/1944"/name).read_bytes().rstrip(b"\n")
ids=read("receipt-index.json")
assert len(ids)==len(set(ids))==8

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
        proc=run(r["argv"],cwd=root/r["cwd"],capture_output=True,timeout=900)
        assert proc.returncode==0 and (proc.stdout,proc.stderr)==tuple(expected),name

for n in (0,5501,5301533):
    assert (root/f"sources/2012/{n}.receipt").read_bytes()==(root/f"receipts/search-{n}.stdout").read_bytes()
with ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(one,(n for n in ids if not n.startswith("search-"))))
for n in ids:
    if n.startswith("search-"):
        one(n)
assert len(scope["git_comparisons"])==9
assert all(row["status"]=="diverged" for row in scope["git_comparisons"])
assert b"protected 9/47/e73 checked" in (root/"receipts/pr-2014.stdout").read_bytes()
print(f"Wave 211 PASS: {len(sources)} pinned blobs, {len(ids)} successful receipts"+("; all replayed" if args.full else ""))
