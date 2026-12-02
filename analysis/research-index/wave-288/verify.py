"""Verify Wave 288 source pins and independently recorded receipts."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
import json
from pathlib import Path
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
parser=ArgumentParser()
parser.add_argument("--full", action="store_true", help="rerun the independent and original Python controls")
parser.add_argument("--native", action="store_true", help="rebuild and rerun both pinned GMP programs")
args=parser.parse_args()
path=root/"manifest.json"
manifest=json.loads(path.read_bytes())
assert set(manifest)=={str(p.relative_to(root)) for p in root.rglob("*")
                       if p.is_file() and p!=path}
for rel,digest in manifest.items():
    assert sha256((root/rel).read_bytes()).hexdigest()==digest,rel
pins=json.loads((root/"indices/blobs.json").read_bytes())
for rel,digest in pins.items():
    body=(root/rel).read_bytes()
    header=f"blob {len(body)}".encode()+bytes([0])
    assert sha1(header+body).hexdigest()==digest,rel
index=json.loads((root/"indices/dependencies.json").read_bytes())
assert index["wave"]==288 and index["h91"]["order_union"]==42
assert index["composite_strip"]["row_condition"]=="gcd(s,108f)=1"
for pr,file in (("2382","root-receipt.txt"),("2387","receipt.txt")):
    assert (root/"receipts"/f"{pr}.txt").read_bytes()==(root/"sources"/pr/file).read_bytes()
print(f"PASS {len(manifest)} Wave 288 seals, {len(pins)} pinned Git blobs and both GMP receipts",flush=True)
if args.full:
    for file,receipt in (("independent.py","independent.txt"),
                         ("sources/2386/verify.py","2386.txt"),
                         ("sources/protected/protected_identities_stdlib.py","protected.txt")):
        out=check_output([sys.executable,"-I","-B",file],cwd=root)
        assert out==(root/"receipts"/receipt).read_bytes(),file
    print("PASS native root grids, phase branches, comparative origin, and protection gates",flush=True)
if args.native:
    with TemporaryDirectory(prefix="wave288-native-") as temp:
        for pr,file in (("2387","replay.cpp"),("2382","verify.cpp")):
            exe=str(Path(temp)/pr)
            check_call(["g++","-O3","-std=c++17",str(root/"sources"/pr/file),"-lgmpxx","-lgmp","-o",exe])
            assert check_output([exe])==(root/"receipts"/f"{pr}.txt").read_bytes()
            print(f"PASS exact GMP replay #{pr}",flush=True)
