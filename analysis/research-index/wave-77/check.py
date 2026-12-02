from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

root=Path(__file__).resolve().parent
def load(path):
    return loads((root/path).read_text())

assert sys.argv[1:] in ([],["--rerun-transport"])
for row in load("source-map.json")["files"]:
    raw=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
manifest=load("manifest.json")["files"]
assert set(manifest)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name!="manifest.json"}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest
receipts=load("receipt-index.json")["receipts"]
assert {name for name,row in receipts.items() if row["exit_code"]==0} >= {
    "frozen-1324","frozen-1327","independent","native-address-retry"}

for name,row in receipts.items():
    assert row==load(f"receipts/{name}.json") and row["id"]==name
    for stream in ("stdout","stderr"):
        item=row[stream]
        assert manifest[item["path"]]==item["sha256"]
    if row["exit_code"] or (row["argv"][0]=="timeout" and not sys.argv[1:]):
        continue
    result=run(row["argv"],cwd=root/row["cwd"],capture_output=True,check=True)
    for stream in ("stdout","stderr"):
        assert sha256(getattr(result,stream)).hexdigest()==row[stream]["sha256"]
assert load("scope.json")["best"]=={
    "historical_367":{"overall_numerator":224885250841757,"every_mod216_slice_numerator":227577731963248},
    "inherited_1185":{"overall_numerator":224883775765992,"every_mod216_slice_numerator":227576280560369},
    "denominator":"1000000000000000000"}
print("PASS Wave 77: pins, receipt digests, independent physical and valuation checks")
