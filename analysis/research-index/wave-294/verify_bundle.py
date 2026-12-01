"""Check the exact Wave 294 source pins, receipts, and physical window replays."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

root=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument("--full",action="store_true")
args=p.parse_args()
manifest=json.loads((root/"manifest.json").read_bytes())
assert set(manifest)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name!="manifest.json"}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name
for name,digest in (
    ("hybrid_tail.py","29b0c848aa5aff5022077f037c551b24dc4576ee1b1a9c1702726a3d31cf9f28"),
    ("hybrid_window.py","3bd5933866f8881b39b8e456adf00fc65167aee25703d7dd892e19cc6f438b01"),
    ("sources/Q1-source.zip","c43e6c4451055a4295dde1adcd0738eeff4ccc2240a75573fe06483ed852e4ee"),
    ("sources/size_dependent_signed_tail_result.json","17f42ebd535032243eadb2cb4e751f7b1312fae34f94d9911b84d2247015317a"),
):
    assert sha256((root/name).read_bytes()).hexdigest()==digest
for name in ("coarse","fine","window"):
    assert (root/"receipts"/f"{name}.txt").read_bytes()==(root/"sources"/f"{name}-receipt.txt").read_bytes()
assert [int(row.split()[-1]) for row in (root/"receipts/independent-tail.txt").read_text().splitlines()[1:]]==[911844057,502760534]
rows=(root/"receipts/window.txt").read_text().splitlines()
assert [int(line.split()[-1]) for line in rows]==[
    224202375284334,224202090733512,224202319051060,224202051958329]
assert 224202331699700-224202319051060==12648640
assert 904194963-790277924==113917039
signed=(root/"receipts/signed-cap-table.txt").read_text()
assert "all_62_size_dependent_caps_verified True" in signed
moment=json.loads((root/"receipts/physical-moment.raw.json").read_bytes())
assert (moment["K42_upper_num"],moment["K42_upper_den"])==(276048209661,10**12)
assert (moment["physical_rows"],moment["continuation_moves"])==(226191,701)
assert (root/"receipts/window.txt").read_bytes()==subprocess.check_output([
    sys.executable,"-IB","hybrid_window.py","sources/window.py","sources/size_dependent_signed_tail_result.json"],cwd=root)
print(f"PASS {len(manifest)} exact file seals, all four physical-window rows, 62 signed entries, and both moment scopes",flush=True)

def run_case(case):
    argv,name=case
    expected=(root/"receipts"/name).read_bytes()
    assert subprocess.check_output([sys.executable,"-IB",*argv],cwd=root)==expected,name

def unpack(src,dest):
    with ZipFile(src) as z:
        for m in z.infolist():
            n=Path(m.filename)
            assert not n.is_absolute() and ".." not in n.parts
        z.extractall(dest)

if args.full:
    with ThreadPoolExecutor(max_workers=3) as exe:
        list(exe.map(run_case, (
            (["hybrid_tail.py"],"coarse.txt"),(["hybrid_tail.py","--fine"],"fine.txt"),
            (["independent_tail.py"],"independent-tail.txt"),
        )))
    with TemporaryDirectory() as td:
        unpack(root/"sources/Q1-source.zip",td)
        package=Path(td)/"A303656_Q1_R6"
        bd=package/"boundary_payment"
        unpack(bd/"M1-source.zip",bd/"M1_source")
        assert (package/"conductor_mechanism/size_dependent_signed_tail_result.json").read_bytes()==(
            root/"sources/size_dependent_signed_tail_result.json").read_bytes()
        actual=json.loads(subprocess.check_output([sys.executable,"-B",str(bd/"verify_k42_independent.py")]))
        for x in (actual,moment):
            x.pop("elapsed_seconds_informative_only")
        assert actual==moment
        assert (root/"receipts/signed-cap-table.txt").read_bytes()==subprocess.check_output(
            [sys.executable,"-B",str(bd/"verify_size_dependent_signed_independent.py")])
    print("PASS all three tail meshes, original physical moment, and independent signed table")
