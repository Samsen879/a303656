"""Verify command, source and exit pins for every R06 attempt."""
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json

root = Path(__file__).resolve().parent
review = json.loads((root/"review.json").read_text())
runs = [json.loads(line) for line in (root/"REPLAY.jsonl").read_text().splitlines()]
assert len(review) == len(runs) == 9
failed = {"x03_fixed_3465", "x03_fixed_3465_retry"}
for entry, run in zip(review,runs,strict=True):
    assert all(run[k]==v for k,v in entry.items())
    for path, digest in run["files"].items():
        b = (root/path).read_bytes()
        if run["check"] in failed:
            b = b.replace(b"assert largest == 3465",b"assert largest == 1155")
        if run["check"] == "x03_fixed_3465":
            b = b.replace(b"len(factors) == 24",b"len(factors) == 25")
        assert sha256(b).hexdigest()==digest
    assert run["image"]=="python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
    assert 0 <= run["elapsed_seconds"] <= 20
    if run["check"] in failed:
        assert run["exit"]==1 and "AssertionError" in run["stderr"]
    else:
        assert run["exit"]==0 and run["stdout"] and not run["stderr"]
assert {run["check"] for run in runs} == failed | {
    "s1_log","s2_kernel","s3_guards","s4_pairing","s4_head","s4_order","x03_fixed_3465_final"}
start = datetime.fromisoformat(runs[0]["started_utc"])
end = datetime.fromisoformat(runs[-1]["started_utc"])
assert (end-start).total_seconds() + runs[-1]["elapsed_seconds"] <= 1800
print("PASS: seven successful checks, two corrected X03 assertions with original source pins")
