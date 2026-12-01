"""Validate and replay the Wave 176 audit bundle."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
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
assert {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} == set(manifest)|{"manifest.json"}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name
scope=read("scope.json")
heads={r["number"]:r["head_sha"] for r in scope["audited_heads"]}
heads.update({r["pr"]:r["head"] for r in scope["dependency_heads"]})
sources=read("source-map.json")["sources"]
assert len(sources)==7
for row in sources:
    assert heads[row["pr"]]==row["head"]
    b=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
ids=read("receipt-index.json")
assert ids==["pr-1832","pr-1833","pr-1834","independent","independent-coordinates"]
for name in ids:
    r=read(f"receipts/{name}.json")
    assert r["id"]==name and r["exit_code"]==0 and r["wall_seconds"]>0
    expected=[]
    for stream in ("stdout","stderr"):
        row=r[stream]
        b=(root/row["path"]).read_bytes()
        assert sha256(b).hexdigest()==row["sha256"]
        expected.append(b)
    if args.full:
        proc=run(r["argv"],cwd=root/r["cwd"],capture_output=True,timeout=180)
        assert (proc.returncode,proc.stdout,proc.stderr)==(0,*expected),name
assert len(scope["git_comparisons"])==8
assert all(row["status"]=="diverged" for row in scope["git_comparisons"])
assert scope["results"]["1833"]["inclusive_endpoints"]==[97,98]
assert scope["results"]["1834"]["maximal_cap_multipliers"]==[63,85,225,2057,5369]
print(f"Wave 176 PASS: {len(sources)} pinned blobs, {len(ids)} receipts"+("; all replayed" if args.full else ""))
