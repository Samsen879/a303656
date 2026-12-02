"""Verify Wave 208 and optionally rerun its nine successful receipts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run

root=Path(__file__).resolve().parent
parser=ArgumentParser(description=__doc__)
parser.add_argument("--full",action="store_true")
parser.add_argument("--fixtures",action="store_true")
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
for n in (1992,1998):
    assert (root/f"sources/{n}/protected.py").read_bytes()==(root/"sources/1885/check.py").read_bytes()
name="rank7_theta_trace_corestriction.py"
for n in (1994,1997):
    literal=(root/f"sources/{n}"/name).read_bytes()
    earlier=(root/"sources/1944"/name).read_bytes()
    assert literal.rstrip(b"\n")==earlier.rstrip(b"\n")
for n in (5301533,956353):
    assert (root/f"sources/1995/{n}.receipt").read_bytes()==(root/f"receipts/search-{n}.stdout").read_bytes()
ids=read("receipt-index.json")
assert len(ids)==len(set(ids))==9

def one(name):
    r=read(f"receipts/{name}.json")
    assert r["id"]==name and r["exit_code"]==0 and r["wall_seconds"]>0
    expected=[]
    for stream in ("stdout","stderr"):
        row=r[stream]
        b=(root/row["path"]).read_bytes()
        assert sha256(b).hexdigest()==row["sha256"]
        expected.append(b)
    if args.full or (args.fixtures and not name.startswith("search-")):
        proc=run(r["argv"],cwd=root/r["cwd"],capture_output=True,timeout=900)
        assert proc.returncode==0 and (proc.stdout,proc.stderr)==tuple(expected),name

with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(one,(n for n in ids if not n.startswith("search-"))))
# Each bucket search uses about 1.4 GiB.
for name in ids:
    if name.startswith("search-"):
        one(name)
assert len(scope["git_comparisons"])==8
assert all(row["status"]=="diverged" for row in scope["git_comparisons"])
assert b"protected 9/47/e73 checked" in (root/"receipts/protected.stdout").read_bytes()
print(f"Wave 208 PASS: {len(sources)} pinned blobs, {len(ids)} successful receipts"+("; all replayed" if args.full else ("; seven fixtures replayed" if args.fixtures else "")))
