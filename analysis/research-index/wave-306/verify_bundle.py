"""Authenticate the archived sources and replay the Wave 306 certificates."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
sources = root / "sources"
receipts = root / "receipts"
parser = ArgumentParser()
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

manifest_path = root / "manifest.json"
manifest = json.loads(manifest_path.read_bytes())
assert set(manifest) == {
    str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p != manifest_path
}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest() == digest, name


def check_pins():
    for row in json.loads((root/"indices"/"blobs.json").read_bytes()):
        p = sources/str(row["pr"])/Path(*Path(row["path"]).parts[2:])
        raw = p.read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == row["sha"], p
    for wave in ("292","295","305"):
        base = (sources/"updates" if wave in ("292","295") else sources)/f"wave-{wave}"
        index = json.loads((base/"manifest.json").read_bytes())
        for name,digest in index.items():
            p=base/name
            if wave=="305" and not p.exists():
                continue  # Only the listed independent-engine inputs were copied.
            assert sha256(p.read_bytes()).hexdigest()==digest, p
        if wave=="305":
            assert sha256((base/"independent.py").read_bytes()).hexdigest()==index["independent.py"]


check_pins()
inherited = receipts/"2451-groups.txt"
assert inherited.read_bytes()+(receipts/"2451.txt").read_bytes()==(sources/"2451"/"root-receipt.txt").read_bytes()
assert (receipts/"2450.txt").read_bytes() == (sources/"2450"/"root-receipt.txt").read_bytes()
assert (receipts/"independent-full.txt").read_text().splitlines()[-10:] == (receipts/"2451.txt").read_text().splitlines()
actual = [int(line.split()[-1]) for line in (receipts/"2451.txt").read_text().splitlines()]
assert actual == [224206925079560,224206775920961,224202762352401,224202339849087,
                  224202659541226,224202269209584,224202763462976,224202660556058,
                  224202763621887,224202660701272]
assert 224202660650116-actual[7]==94058
assert actual[7]<224202660650116<actual[9]


def run(job):
    argv,name = job
    text = subprocess.check_output([sys.executable,"-IB",*map(str,argv)],cwd=root)
    assert text==(receipts/name).read_bytes(), name


basic = [
    ([sources/"2451"/"replay.py",sources/"updates"],"2451.txt"),
    ([sources/"2450"/"replay.py"],"2450.txt"),
    ([sources/"2449"/"replay.py"],"2449.txt"),
    ([root/"independent.py"],"independent-guards.txt"),
    ([root/"boundary.py"],"boundary.txt"),
]
with ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(run,basic))
print(f"PASS {len(manifest)} file hashes, two physical scalers, exact onset and independent scope controls",flush=True)
if args.full:
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(run, [
            ([sources/"2451"/"groups.py"],"2451-groups.txt"),
            ([root/"independent.py","--full-groups"],"independent-full.txt"),
        ]))
    print("PASS full two-architecture order panels through 2^24 and their scaler readback")
