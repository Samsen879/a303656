from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

root=Path(__file__).resolve().parent
def read(name):
    return loads((root/name).read_text())

assert sys.argv[1:] in ([],["--rerun-charts"])
for row in read("source-map.json")["files"]:
    data=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["sha"]
files=read("manifest.json")["files"]
actual={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name!="manifest.json"}
assert set(files)==actual
for name,digest in files.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest
records=read("receipt-index.json")["receipts"]
assert set(records)=={"atlas-1312","charts-016","constituent-1312","frozen-1315","independent-1315","independent-1312"}
for name,row in records.items():
    assert row==read(f"receipts/{name}.json") and row["exit_code"]==0 and row["id"]==name
    for stream in ("stdout","stderr"):
        assert files[row[stream]["path"]]==row[stream]["sha256"]
    if row["argv"][0]=="timeout" and not sys.argv[1:]:
        continue
    result=run(row["argv"],cwd=root/row["cwd"],capture_output=True,check=True)
    for stream in ("stdout","stderr"):
        assert sha256(getattr(result,stream)).hexdigest()==row[stream]["sha256"]
assert read("scope.json")["best"]=={
    "historical_367":{"overall_numerator":224885250841757,"every_mod216_slice_numerator":227577731963248},
    "inherited_1185":{"overall_numerator":224883775765992,"every_mod216_slice_numerator":227576280560369},
    "denominator":"1000000000000000000"}
print("PASS Wave 75: pinned sources, receipt digests, finite-depth CRT energy, and atlas coverage controls")
