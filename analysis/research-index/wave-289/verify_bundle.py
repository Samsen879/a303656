"""Verify the local Wave 289 seals and optionally rerun all exact receipts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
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
index=json.loads((root/"indices/scope.json").read_bytes())
assert index["earlier_onset"]["s"]==64 and index["existing_tighter"]["s"]==65
assert index["matching_2384_tail_threshold_at_1e24"]==743408440
assert not index["matching_2384_at_s64_proved"] and not index["remote_writes"]
assert (root/"receipts/window.txt").read_bytes()==(root/"receipts/conservative-window.txt").read_bytes()
print(f"PASS {len(manifest)} Wave 289 file seals and both pinned #2384 inputs",flush=True)
def replay(job):
    script,receipt=job
    out=subprocess.check_output([sys.executable,"-I","-B",script],cwd=root)
    assert out==(root/"receipts"/receipt).read_bytes(),script
    return receipt
if opts.full:
    jobs=(("tail.py","tail.txt"),("window.py","window.txt"),
          ("conservative_window.py","conservative-window.txt"),
          ("independent.py","independent.txt"),
          ("independent_tail.py","independent-tail.txt"),
          ("extra_window.py","extra-window.txt"))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for receipt in pool.map(replay,jobs):
            print(f"PASS {receipt}",flush=True)
