"""Bind R02 receipt identities to the reviewed inputs and captured output."""
import hashlib
import json
from pathlib import Path

here=Path(__file__).resolve().parent
review=json.loads((here/"review.json").read_text())
receipts=[json.loads(row) for row in (here/"REPLAY.jsonl").read_text().splitlines()]
assert len(review)==len(receipts)==14
assert len({row["check"] for row in review})==len(review)
for expected,result in zip(review,receipts):
    assert all(result[k]==v for k,v in expected.items())
    for source,digest in expected["files"].items():
        assert hashlib.sha256((here/source).read_bytes()).hexdigest()==digest
    assert result["image"]=="python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
    assert result["exit"]==0 and result["stdout"] and not result["stderr"]
print("PASS: 14 pinned receipts, including one receipt-arithmetic check")
