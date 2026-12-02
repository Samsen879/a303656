"""Verify and optionally replay the local Wave 186 audit."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
root=Path(__file__).resolve().parent
p=ArgumentParser(description=__doc__)
p.add_argument("--full",action="store_true")
args=p.parse_args()
def read(name):
    return loads((root/name).read_text())
manifest=read("manifest.json")
assert {str(f.relative_to(root)) for f in root.rglob("*") if f.is_file()}==set(manifest)|{"manifest.json"}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name
scope=read("scope.json")
heads={row["number"]:row["head_sha"] for row in scope["audited_heads"]}
heads.update({row["pr"]:row["head"] for row in scope["dependency_heads"]})
sources=read("source-map.json")["sources"]
assert len(sources)==14
for row in sources:
    assert heads[row["pr"]]==row["head"]
    b=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
ids=read("receipt-index.json")
assert len(ids)==6 and len(set(ids))==6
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
assert len(scope["git_comparisons"])==7
assert all(row["status"]=="diverged" for row in scope["git_comparisons"])
assert scope["results"]["1877"]["quotient_rank"] == 39
assert scope["results"]["1877"]["tag_count"] == 7680
assert not scope["results"]["1876"]["global_update"]
assert scope["results"]["1878"]["literal_C_T"] == "UNKNOWN"
print(f"Wave 186 PASS: {len(sources)} pinned blobs, {len(ids)} receipts"+("; all replayed" if args.full else ""))
