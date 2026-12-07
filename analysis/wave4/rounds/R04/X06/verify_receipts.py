"""Bind each R04 receipt to its reviewed checker bytes and measured disposition."""

from hashlib import sha256
import json
from pathlib import Path

root=Path(__file__).resolve().parent
review=json.loads((root/"review.json").read_text())
receipts=[json.loads(line) for line in (root/"REPLAY.jsonl").read_text().splitlines()]
assert len(review)==len(receipts)==11
assert len({row["check"] for row in review})==11
blocked={"s2_g6_1","s2_g6_-1"}
for item,run in zip(review,receipts):
    assert all(run[k]==v for k,v in item.items())
    for path,digest in run["files"].items():
        assert sha256((root/path).read_bytes()).hexdigest()==digest
    assert run["image"]=="python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
    if run["check"] in blocked:
        assert run["exit"]==137
    else:
        assert run["exit"]==0 and run["stdout"] and not run["stderr"]
print("PASS: 11 pinned attempts, nine successful component checks, two resource-limited mixed G6 attempts")
