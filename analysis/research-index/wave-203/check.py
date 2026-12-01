"""Verify and optionally replay the local Wave 203 audit."""
from argparse import ArgumentParser
from ast import literal_eval
from ast import literal_eval
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import run
root=Path(__file__).resolve().parent
p=ArgumentParser(description=__doc__)
p.add_argument("--full",action="store_true")
args=p.parse_args()
def read(name):
    return loads((root/name).read_text())
manifest=read("manifest.json")
assert {str(f.relative_to(root)) for f in root.rglob("*") if f.is_file()}==set(manifest)|{"manifest.json"}
for name,digest in manifest.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest,name
scope=read("scope.json")
heads={row["number"]:row["head_sha"] for row in scope["audited_heads"]}
heads.update({row["pr"]:row["head"] for row in scope["dependency_heads"]})
sources=read("source-map.json")["sources"]
assert len(sources)==22
for row in sources:
    assert heads[row["pr"]]==row["head"]
    b=(root/row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
ids=read("receipt-index.json")
assert len(ids)==9 and len(set(ids))==9
def normalized_stdout(name, stream):
    if name != "pr-1963":
        return stream
    prefix=b"two-split certificate "
    result=[]
    found=0
    for line in stream.splitlines(keepends=True):
        if line.startswith(prefix):
            values=literal_eval(line[len(prefix):].decode("ascii"))
            assert isinstance(values,dict) and all(isinstance(k,str) and type(v)is int for k,v in values.items())
            ending=line[len(line.rstrip(b"\r\n")):]
            line=prefix+repr(dict(sorted(values.items()))).encode("ascii")+ending
            found+=1
        result.append(line)
    assert found==1
    return b"".join(result)
assert normalized_stdout("pr-1963",b"keep\ntwo-split certificate {'z': 2, 'a': 1}\n") == b"keep\ntwo-split certificate {'a': 1, 'z': 2}\n"
def one(name):
    r=read(f"receipts/{name}.json")
    assert r["id"]==name and r["exit_code"]==0 and r["wall_seconds"]>0
    expected=[]
    for stream in ("stdout","stderr"):
        row=r[stream]
        b=(root/row["path"]).read_bytes()
        assert sha256(b).hexdigest()==row["sha256"]
        expected.append(b)
    if args.full:
        proc=run(r["argv"],cwd=root/r["cwd"],capture_output=True,timeout=240)
        assert proc.returncode==0 and proc.stderr==expected[1],name
        if name=="pr-1953":
            # The pinned source inserts keys while traversing a set. Its
            # printed dictionary order varies across Python runtimes.
            def semantic(data):
                first,second=data.decode().splitlines()
                a,b=first.removeprefix("shelves ").split(" depths ",1)
                assert first.startswith("shelves ") and second.startswith("literal plus endpoints ")
                return tuple(map(literal_eval,(a,b,second.removeprefix("literal plus endpoints "))))
            assert semantic(proc.stdout)==semantic(expected[0]),name
        else:
            assert proc.stdout==expected[0],name
with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(one,ids))
assert len(scope["git_comparisons"])==10
assert all(row["status"]=="diverged" for row in scope["git_comparisons"])
assert (root/"sources/1964/h91_crossphase.py").read_bytes() == (root/"sources/1885/check.py").read_bytes()
assert b"protected 9/47/e73 checked" in (root/"receipts/protected-1964.stdout").read_bytes()
name="rank7_theta_trace_corestriction.py"
assert (root/"sources/1965"/name).read_bytes() == (root/"sources/1944"/name).read_bytes()
assert (root/"sources/1965/rank7_theta_binomial_joint.py").read_bytes() == (root/"sources/1961/genus2_twists.py").read_bytes()
assert scope["results"]["1965"]["aligned_support_bits"] == 9887
assert scope["results"]["1963"]["opposite_order_passes"] == 81555
print(f"Wave 203 PASS: {len(sources)} pinned blobs, {len(ids)} receipts"+("; all replayed" if args.full else ""))
