"""Validate pinned #2418 byte identities and replay exact native receipts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument("--full",action="store_true")
args=p.parse_args()
files=json.loads((root/"manifest.json").read_bytes())
assert set(files)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name!="manifest.json"}
for name,digest in files.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name
for row in json.loads((root/"indices/pins.json").read_bytes()):
    path=root/"sources"/Path(*Path(row["path"]).parts[2:])
    data=path.read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["sha"],path
    assert row["head"]=="147a9b88e92c170be877ff265f33582a32a116a2"
for name in ("group","tail","window"):
    assert (root/"receipts"/f"{name}.txt").read_bytes()==(root/"sources"/f"{name}-receipt.txt").read_bytes()
assert (root/"receipts/tail-independent.txt").read_text().split()[-1]=="1453014302"
s=(root/"receipts/window.txt").read_text().splitlines()
assert [int(x.split()[-1]) for x in s]==[
    224202763260644,224202340482210,224202561704290,
    224202660650116,224202269980891,224202459093762
]
assert [int(s[i].split()[3]) for i in (2,5)]==[976697880,874087352]
assert 874087352>790277924
mol=json.loads((root/"receipts/physical-moment.raw.json").read_bytes())
assert (mol["K42_upper_num"],mol["K42_upper_den"])==(276048209661,10**12)
assert "all_62_size_dependent_caps_verified True" in (root/"receipts/signed-cap-table.txt").read_text()
ind=(root/"receipts/independent.txt").read_text().splitlines()
assert [int(line.split()[-1]) for line in ind[-2:]]==[877845847,803457356]

def run_case(item):
    argv,rec=item
    assert subprocess.check_output([sys.executable,"-IB",*argv],cwd=root)==(root/"receipts"/rec).read_bytes(),rec

run_case((["sources/window.py","sources/wave290/window.py","sources/posterior.json"],"window.txt"))
print(f"PASS {len(files)} exact seals and all four real-window caps plus both zero-tail controls",flush=True)
if args.full:
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(run_case,[
            (["sources/group.py"],"group.txt"),(["independent.py"],"independent.txt"),
            (["sources/s62_tail.py"],"tail.txt"),(["tail_audit.py"],"tail-independent.txt"),
        ]))
    print("PASS both shared-order gate replays and both directed s62 tail meshes")
