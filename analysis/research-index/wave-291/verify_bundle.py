"""Verify the local Wave 291 archive and replay receipts."""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import zipfile

root=Path(__file__).resolve().parent
p=ArgumentParser()
p.add_argument("--full",action="store_true",help="rerun the 27 supplied final checks")
args=p.parse_args()
mf=root/"manifest.json"
manifest=json.loads(mf.read_bytes())
assert set(manifest)=={str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p!=mf}
for file,digest in manifest.items():
    assert sha256((root/file).read_bytes()).hexdigest()==digest,file
idx=json.loads((root/"indices/scope.json").read_bytes())
archive=root/"sources/Q1-source.zip"
assert sha256(archive.read_bytes()).hexdigest()==idx["q1_archive_sha256"]
receipt=(root/"receipts/package-final.raw.txt").read_text().splitlines()
assert len(receipt)==28 and all(json.loads(l)["exit_code"]==0 for l in receipt[:-1])
assert receipt[-1].startswith("PASS:")
for file,payment,cap in (
    ("independent_invoice.log",688923188,224202273929598),
    ("independent_s65_step_invoice.log",527435287,224202112441697),
    ("independent_fourier_s64_step_invoice.log",746693290,224202331699700),
):
    data=json.loads((root/"receipts"/file).read_bytes())
    assert (data["round_once_payment"],data["cap_ticks"])==(payment,cap)
for file,n in (("producer-s65-tail.txt",848909291),("producer-s64-tail.txt",880262362)):
    assert f"BH ceiling /1e24 {n}" in (root/"receipts"/file).read_text()
print(f"PASS {len(manifest)} Wave 291 file seals and three separated invoice receipts",flush=True)
assert subprocess.check_output([sys.executable,"-I","-B","independent.py"],cwd=root)==(root/"receipts/independent.txt").read_bytes()
print("PASS independent rational controls",flush=True)
if args.full:
    with TemporaryDirectory(prefix="wave291-audit-") as td:
        with zipfile.ZipFile(archive) as z:
            for member in z.infolist():
                path=Path(member.filename)
                assert not path.is_absolute() and ".." not in path.parts
            z.extractall(td)
        base=Path(td)/"A303656_Q1_R6"
        out=subprocess.check_output([sys.executable,"-B","replay.py","--mode","final"],cwd=base)
        lines=out.decode().splitlines()
        assert len(lines)==28 and all(json.loads(l)["exit_code"]==0 for l in lines[:-1])
        assert lines[-1].startswith("PASS:")
        print("PASS all 27 exact package replays",flush=True)
