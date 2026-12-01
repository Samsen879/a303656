
"""Verify immutable Wave 280 inputs, and optionally replay the checks."""
import argparse
from hashlib import sha1, sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

root = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--full", action="store_true")
ap.add_argument("--lean", type=Path)
args = ap.parse_args()
manifest = json.loads((root / "manifest.json").read_bytes())
assert set(manifest) == {str(f.relative_to(root)) for f in root.rglob("*")
                         if f.is_file() and f.name != "manifest.json"}
for name,digest in manifest.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest, name
pins = json.loads((root / "source-map.json").read_bytes())
for name, pin in pins.items():
    raw = (root / name).read_bytes()
    assert sha256(raw).hexdigest() == pin["sha256"], name
    if "git_blob" in pin:
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == pin["git_blob"], name
stock = (root / "sources/lean/source.tar.xz").read_bytes()
assert sha256(stock).hexdigest() == "a815532c5a8a911994e5d695bfdbcba3c2bcb11d3fb55666f1b3a1d1ee3d23ea"
with tarfile.open(fileobj=BytesIO(stock), mode="r:xz") as t:
    for m in t.getmembers():
        assert m.isfile()
        assert t.extractfile(m).read() == (root / "sources/lean" / m.name).read_bytes()
print(f"PASS {len(manifest)} local seals and {len(pins)} source pins")
if args.full:
    scripts = ("P2_minimal.py", "strengthened_range_check.py",
               "two_parameter_physical_family_check.py", "protected_frozen_audit.py",
               "two_parameter_injectivity_check.py")
    jobs = [(f"sources/2345/{name}", f"receipts/{name}.txt") for name in scripts]
    jobs += [("sources/lean/verify-stock.py", "receipts/verify-stock.py.txt"),
             ("independent.py", "receipts/independent.py.txt")]
    for script,receipt in jobs:
        out = subprocess.check_output([sys.executable,"-I","-B",script], cwd=root)
        assert out == (root/receipt).read_bytes(), receipt
        print(f"PASS {receipt}", flush=True)
if args.lean is None:
    print("Lean kernel checks not requested. Pass --lean with an installed Lean 4.28.0 binary.")
else:
    lean = args.lean.resolve(strict=True)
    with tempfile.TemporaryDirectory(prefix="a303656-wave280-") as td:
        directory = Path(td)
        for name in (root / "sources/lean").iterdir():
            if name.suffix != ".xz":
                shutil.copyfile(name,directory/name.name)
        subprocess.run(["sh","replay.sh"],cwd=directory,
                       env={**os.environ,"LEAN":str(lean)},check=True)

