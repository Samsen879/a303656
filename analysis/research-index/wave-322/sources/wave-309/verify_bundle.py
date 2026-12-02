"""Verify the immutable Wave 309 sources and run both complete certificate paths."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
sources=root/"sources"
receipts=root/"receipts"
manifest=root/"manifest.json"
entries=json.loads(manifest.read_bytes())
assert set(entries)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p!=manifest}
for p,h in entries.items():
    assert sha256((root/p).read_bytes()).hexdigest()==h,p

def blob(path):
    b=path.read_bytes()
    return sha1(f"blob {len(b)}\0".encode()+b).hexdigest()

for r in json.loads((root/"indices/blobs.json").read_bytes()):
    p=sources/str(r["pr"])/Path(r["path"]).name
    assert blob(p)==r["sha"],p

dep=json.loads((root/"indices/dependencies.json").read_bytes())
u=sources/"updates"
for r in dep["source_index_manifests"]:
    w=f"wave-{r['wave']}"
    p=sources/"index-readback"/f"{w}-manifest.json"
    assert blob(p)==r["git_blob"]
    files=json.loads(p.read_bytes())
    for name in r["common_files"]:
        assert sha256((u/w/name).read_bytes()).hexdigest()==files[name]
for d in u.iterdir():
    m=json.loads((d/"manifest.json").read_bytes())
    for path in d.rglob("*"):
        if path.is_file() and path!=d/"manifest.json":
            assert sha256(path.read_bytes()).hexdigest()==m[str(path.relative_to(d))],path

for n in (2458,2459):
    assert (receipts/f"{n}.txt").read_bytes()==(sources/str(n)/"root-receipt.txt").read_bytes()
data=(receipts/"2458.txt").read_text().splitlines()
numbers=[int(x.split()[-1]) for x in data if x.startswith("caps_")]
assert numbers==[224202744834915,224202635363780,224202765088092,224202653929351,
                 224203248213459,224203100170913,224202899050710,224202751008165]
assert data[8].endswith("2612952226]")
assert (receipts/"signed-diagnostic.txt").read_text().splitlines()[-3:]==[
    "tight terminal saving 2024157",
    "signed budget, first block, latter block, first block target 550708623 623404533 425645689 125062934",
    "tight minimum using the low-block relaxation alone 1141618850",
]

def compare(job):
    argv,name=job
    got=subprocess.check_output([sys.executable,"-IB",*map(str,argv)],cwd=root)
    expect=(receipts/name).read_bytes() if name else b""
    assert got==expect,name

jobs=[
    ([sources/"2458"/"bundle.py",u],"2458.txt"),
    ([sources/"2458"/"guards.py"],None),
    ([sources/"2456"/"verify.py"],"2456.txt"),
    ([sources/"2459"/"verify.py"],"2459.txt"),
    ([root/"independent.py"],"independent.txt"),
    ([root/"signed_diagnostic.py"],"signed-diagnostic.txt"),
]
with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(compare,jobs))
print(f"PASS {len(entries)} file hashes, both complete tail meshes, both whole-window scalers, terminal diagnostic and 48 signed bands")
