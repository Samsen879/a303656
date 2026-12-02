"""Check the complete source and transcript seal and replay the two exact ledgers."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
mf = root / "manifest.json"
index = json.loads(mf.read_bytes())
assert set(index) == {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p != mf}
for name, digest in index.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest, name
for filename, receipt in (
    ("constants.py", "constants.txt"),
    ("window_family.py", "windows.txt"),
    ("boundary.py", "boundary.txt"),
    ("independent.py", "independent.txt"),
):
    actual = subprocess.check_output([sys.executable, "-I", "-B", filename], cwd=root)
    assert actual == (root / "receipts" / receipt).read_bytes(), filename

rows = (root / "receipts/windows.txt").read_text().splitlines()
assert len(rows) == 21
head = 224201585006408
for s, row in enumerate(rows, 57):
    a, z, h3, h5, t, p, cap = row.split()
    assert int(a) == s and int(z) == 2**(s-2)
    assert F(t)*10**24 == int(F(t)*10**24)
    assert int(p)+head+2 == int(cap)
assert (root / "receipts/windows.txt").read_bytes() == (root / "sources/expected-family.txt").read_bytes()
print(f"PASS {len(index)} source and receipt seals, 21 family rows, 4 matching-boundary rows, independent guards and order-majorant minor")
