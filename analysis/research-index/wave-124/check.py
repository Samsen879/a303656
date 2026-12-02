"""Validate Wave 124 offline; --full reruns cheap controls, --gmp reruns #1593."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
parser=ArgumentParser(description=__doc__)
parser.add_argument("--full",action="store_true")
parser.add_argument("--gmp",action="store_true")
args=parser.parse_args()

def read_json(path):
    return loads((root/path).read_text())

manifest=read_json("manifest.json")
assert {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} == set(manifest)|{"manifest.json"}
for rel, fixed in manifest.items():
    assert sha256((root/rel).read_bytes()).hexdigest()==fixed, rel

sources=read_json("source-map.json")["sources"]
assert len(sources)==18
for row in sources:
    data=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"],row["local"]

ids=read_json("receipt-index.json")
assert ids==["pr-1592","independent","pr-1593"]
for name in ids:
    receipt=read_json(f"receipts/{name}.json")
    assert receipt["id"]==name and receipt["exit_code"]==0 and receipt["wall_seconds"]>0
    streams={}
    for stream in ("stdout","stderr"):
        record=receipt[stream]
        streams[stream]=(root/record["path"]).read_bytes()
        assert sha256(streams[stream]).hexdigest()==record["sha256"],name
    if name=="pr-1593":
        if not args.gmp:
            continue
        with TemporaryDirectory() as temp:
            source=root/"sources/1593"
            run(["cc","-O2",str(source/"batch.c"),"-lgmp","-o",str(Path(temp)/"batch")],
                check=True,timeout=30)
            proc=run([*receipt["argv"][:-1],str(source/"verify.py")],cwd=temp,
                     capture_output=True,timeout=240)
    elif args.full:
        proc=run(receipt["argv"],cwd=root/receipt["cwd"],capture_output=True,timeout=30)
    else:
        continue
    assert (proc.returncode,proc.stdout,proc.stderr)==(0,streams["stdout"],streams["stderr"]),name

scope=read_json("scope.json")
assert scope["results"]["1592"]["threshold"]=="2^(2^1280)"
assert scope["results"]["1592"]["worst_slices"]==[71,179]
assert scope["results"]["1593"]["half_factors"]==1246
print(f"Wave 124 PASS: {len(sources)} pinned blobs, {len(ids)} receipts"
      + ("; cheap checks rerun" if args.full else "")
      + ("; GMP rerun" if args.gmp else ""))
