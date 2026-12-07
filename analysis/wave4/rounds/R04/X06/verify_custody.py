"""Verify R04 originals, with optional byte verification of the opaque ZIP."""

from hashlib import sha256
from pathlib import Path
import sys

round_dir=Path(__file__).resolve().parents[1]
manifest=(round_dir/"SHA256SUMS.intake").read_text().splitlines()
excluded="S4-C-EQBASE/original/W4-R04-S4-verifiers.zip"
archive_pin="683984e18328fbf24188bfb15ef0a2e27b68402654fd6bb1f04d4483477ca453"
assert len(manifest)==15
seen=set()
for line in manifest:
    digest,name=line.split(maxsplit=1)
    assert name not in seen
    seen.add(name)
    if name==excluded:
        assert digest==archive_pin and not (round_dir/name).exists()
        if len(sys.argv)==2:
            opaque=Path(sys.argv[1])
            assert opaque.stat().st_size==16626136
            with opaque.open("rb") as stream:
                import hashlib
                assert hashlib.file_digest(stream,"sha256").hexdigest()==digest
        continue
    assert sha256((round_dir/name).read_bytes()).hexdigest()==digest,name
assert excluded in seen
print("PASS: 14 archived originals; original opaque member "+("verified separately" if len(sys.argv)==2 else "excluded with pinned hash"))
