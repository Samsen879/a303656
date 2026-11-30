from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

root = Path(__file__).resolve().parent
def read(name):
    return loads((root/name).read_text())

for source in read("source-map.json")["files"]:
    data = (root/source["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == source["sha"]
files = read("manifest.json")["files"]
actual = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name!="manifest.json"}
assert set(files)==actual
for name,digest in files.items():
    assert sha256((root/name).read_bytes()).hexdigest() == digest
for name,summary in read("receipt-index.json")["receipts"].items():
    assert summary == read(f"receipts/{name}.json")
    assert summary["id"]==name and summary["exit_code"]==0 and summary["argv"][0]=="python3"
    argv = [sys.executable,*summary["argv"][1:]]
    result = run(argv,cwd=root/summary["cwd"],capture_output=True,check=True)
    for stream in ("stdout","stderr"):
        report = summary[stream]
        assert sha256(getattr(result,stream)).hexdigest() == report["sha256"] == files[report["path"]]
print("PASS: fixed Git blobs, receipts, manifest, and both finite replays")
