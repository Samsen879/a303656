from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run

root=Path(__file__).resolve().parent
def read(name):
    return loads((root/name).read_text())
for row in read("source-map.json")["files"]:
    raw=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
files=read("manifest.json")["files"]
assert set(files)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name!="manifest.json"}
for name,digest in files.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest
receipts=read("receipt-index.json")["receipts"]
assert set(receipts)=={"compile-1333","compile-export","export-lattice","frozen-1329","frozen-1333","independent"}
for name,row in receipts.items():
    assert row==read(f"receipts/{name}.json") and row["exit_code"]==0
    for stream in ("stdout","stderr"):
        assert files[row[stream]["path"]]==row[stream]["sha256"]
    if name not in {"frozen-1329","independent"}:
        continue
    result=run(row["argv"],cwd=root/row["cwd"],capture_output=True,check=True)
    for stream in ("stdout","stderr"):
        assert sha256(getattr(result,stream)).hexdigest()==row[stream]["sha256"]
assert read("scope.json")["best"]=={
    "historical_367":{"overall_numerator":224885250841757,"every_mod216_slice_numerator":227577731963248},
    "inherited_1185":{"overall_numerator":224883775765992,"every_mod216_slice_numerator":227576280560369},
    "denominator":"1000000000000000000"}
print("PASS Wave 78: pinned blobs, CLI receipts, signed CRT and split-lattice controls")
