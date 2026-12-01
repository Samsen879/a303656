"""Check the Wave 159 source hashes and replay the local audit."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

def read(name):
    return loads((root / name).read_text())

manifest = read("manifest.json")
transient = {"euler.tmp","euler-fast.tmp"}
transient |= {f"receipts/{name}.{suffix}" for name in ("independent","euler") for suffix in ("json","stdout","stderr")}
assert {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} - transient == set(manifest) | {"manifest.json"}
for path,digest in manifest.items():
    assert sha256((root/path).read_bytes()).hexdigest() == digest, path
sources = read("source-map.json")["sources"]
scope = read("scope.json")
assert len(sources)==6
for row in sources:
    assert scope["results"][str(row["pr"])]["head"] == row["head"]
    b=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
ids=read("receipt-index.json")
assert ids==["pr-1754","pr-1752","pr-1753","independent-optimized","euler-fast"]
for name in ids:
    receipt=read(f"receipts/{name}.json")
    assert receipt["id"]==name and receipt["exit_code"]==0
    expected=[]
    for stream in ("stdout","stderr"):
        row=receipt[stream]
        data=(root/row["path"]).read_bytes()
        assert sha256(data).hexdigest()==row["sha256"]
        expected.append(data)
    if name=="euler-fast":
        assert expected[0]==b"2199513124\n2582923320\n"
    if args.full or name!="euler-fast":
        if name=="euler-fast":
            with TemporaryDirectory(prefix="wave-159-") as folder:
                exe=str(Path(folder)/"euler")
                run(["g++","-O3","-std=c++17",str(root/"euler.cpp"),"-lgmpxx","-lgmp","-o",exe],check=True)
                got=run([exe],cwd=root,capture_output=True,timeout=900)
        else:
            got=run(receipt["argv"],cwd=root,capture_output=True,timeout=120)
        assert (got.returncode,got.stdout,got.stderr)==(0,*expected),name
assert scope["results"]["1753"]["counterexample"]["u_bits"]==[0,1]
print(f"Wave 159 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else "; fast controls rerun"))
