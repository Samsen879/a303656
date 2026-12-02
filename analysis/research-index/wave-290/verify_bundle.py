"""Verify local Wave 290 seals and optionally replay all exact receipts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
p=ArgumentParser()
p.add_argument("--full",action="store_true")
opts=p.parse_args()
mf=root/"manifest.json"
manifest=json.loads(mf.read_bytes())
assert set(manifest)=={str(x.relative_to(root)) for x in root.rglob("*")
                       if x.is_file() and x!=mf}
for rel,digest in manifest.items():
    assert sha256((root/rel).read_bytes()).hexdigest()==digest,rel
for name,h in {
    "verify_tail.py":"aaf80d50231e423a7818a4061d3fede3f1ccc32fc95bbcf2dc827e1e3e2eb39e",
    "window_seed.py":"9e600de83c22b2d7f3c94ada9f373ddc69b4780319846c84f4d9fdbe04591dfb",
}.items():
    assert sha256((root/"sources/2384"/name).read_bytes()).hexdigest()==h
for name,h in {
    "README.md":"64138bd3630bd5291361da89d2f41669cd660a2e",
    "verify_lifts.py":"30792492a3bdebf0037befa96a1d62afdf738fa3",
    "verify_stationary.py":"959c6a572a9e48d7969c0d40b62bcc859386b8d1",
}.items():
    content=(root/"sources/2390"/name).read_bytes()
    assert sha1(f"blob {len(content)}".encode()+bytes([0])+content).hexdigest()==h
index=json.loads((root/"indices/scope.json").read_bytes())
assert index["point"]["s"]==63 and [x["s"] for x in index["existing_tighter"]]==[64,65]
assert not index["matching_s64"]["proved_at_s63"] and not index["remote_writes"]
assert not index["2390"]["full_boolean"]
print(f"PASS {len(manifest)} Wave 290 file seals, both pinned #2384 inputs and all #2390 Git blobs",flush=True)
def replay(job):
    script,receipt=job
    result=subprocess.check_output([sys.executable,"-I","-B",script],cwd=root)
    assert result==(root/"receipts"/receipt).read_bytes(),script
    return receipt
if opts.full:
    jobs=(("tail.py","tail.txt"),("window.py","window.txt"),("independent.py","independent.txt"),
          ("independent_tail.py","independent-tail.txt"),("extra_window.py","extra-window.txt"),
          ("sources/2390/verify_lifts.py","2390-lifts.txt"),("sources/2390/verify_stationary.py","2390-stationary.txt"))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for receipt in pool.map(replay,jobs):
            print(f"PASS {receipt}",flush=True)
