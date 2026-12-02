"""Check pinned exact sources, finite controls and replays."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("--full",action="store_true")
args=parser.parse_args()
manifest=json.loads((root/"manifest.json").read_bytes())
assert set(manifest)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name!="manifest.json"}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name
for row in json.loads((root/"indices/pins.json").read_bytes()):
    name=Path(row["path"])
    file=root/"sources"/str(row["pr"])/Path(*name.parts[2:])
    data=file.read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["sha"],file
for rec,src in (
    ("2400-m1.txt","2400/m1.txt"),("2400-m2.txt","2400/m2.txt"),
    ("2405.txt","2405/root-receipt.txt"),
    ("2406.txt","2406/receipt.txt"),
):
    assert (root/"receipts"/rec).read_bytes()==(root/"sources"/src).read_bytes(),rec
for src,rec in (
    ("independent.py","independent.txt"),("sources/protected_h91.py","protected.txt"),
    ("sources/2405/verify.py","2405.txt"),
    ("sources/2403/q5_two_trace/verify_normalized_two_generator.py","2403.txt"),
):
    assert subprocess.check_output([sys.executable,"-B",src],cwd=root)==(root/"receipts"/rec).read_bytes()
raw=root/"sources/Q5-source.zip"
assert sha256(raw.read_bytes()).hexdigest()=="d03aef8327c8f02071b8359c31fff3ccb602dfc69fa12a7f1b5e7721ccfa244a"
prefix="Q5_H91_evidence/"
with ZipFile(raw) as z:
    for line in z.read(prefix+"MANIFEST.sha256").decode().splitlines():
        digest,name=line.split(maxsplit=1)
        assert sha256(z.read(prefix+name.lstrip("*"))).hexdigest()==digest
compiler=json.loads((root/"receipts/q5-factor-compiler.raw.json").read_bytes())
remote=(root/"sources/2403/root-exact-normalization.txt").read_bytes()
first=(root/"receipts/2403.txt").read_bytes()
assert remote.startswith(first)
remote_compiler=json.loads(remote[len(first):])
def without_timing(result):
    return {k: {a:b for a,b in v.items() if a!="elapsed_seconds"} if isinstance(v, dict) else v
            for k,v in result.items()}
assert without_timing(compiler)==without_timing(remote_compiler)
assert sha256((root/"sources/protected_h91.py").read_bytes()).hexdigest()=="5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
assert sha256((root/"sources/Q2-report-zh.md").read_bytes()).hexdigest()=="b9f75180c5db9c9e3c6912410a594a68cd5b7fa67a96c27ce4054c46092c3ea5"
r=compiler["full_original_input"]
assert (r["division_free_integer_nodes"],r["max_literal_bits"])==(816884,152)
assert r["node_sha256"]=="6dadbb2025937d99d59a274130eb2b1c1a71b7e8c9e27bb4f3b301f6f8ec73db"
assert len(r["mutations_rejected"])==2
print(f"PASS {len(manifest)} seals, pinned exact outputs and independent original H91 controls",flush=True)
if args.full:
    with TemporaryDirectory() as td:
        work=Path(td)
        for pr,cases in ((2400,[(["1"],"2400-m1.txt"),(["2"],"2400-m2.txt")]),
                         (2406,[([],"2406.txt")])):
            exe=work/str(pr)
            subprocess.check_call(["g++","-O3","-std=c++17",str(root/"sources"/str(pr)/"replay.cpp"),
                                   "-lgmpxx","-lgmp","-o",str(exe)])
            for tail,rec in cases:
                assert subprocess.check_output([str(exe),*tail])==(root/"receipts"/rec).read_bytes()
        with ZipFile(raw) as z:
            for member in z.infolist():
                path=Path(member.filename)
                assert not path.is_absolute() and ".." not in path.parts
            z.extractall(work)
        live=json.loads(subprocess.check_output(
            [sys.executable,"-B",str(work/prefix/"q5_two_trace/factor_unit_division_free.py")]))
        assert without_timing(live)==without_timing(compiler)
    print("PASS fresh GMP norms and fixed-factor compiler")
