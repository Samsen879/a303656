"""Verify R03 receipt identities, failures and reviewed source pins."""
from hashlib import sha256
import json
from pathlib import Path

root=Path(__file__).resolve().parent
review=json.loads((root/"review.json").read_text())
receipt=[json.loads(line) for line in (root/"REPLAY.jsonl").read_text().splitlines()]
assert len(review)==len(receipt)==13
assert len({row["check"] for row in review})==13
failures={"s2_orders","s3_union"}
for plan,run in zip(review,receipt):
    assert all(run[k]==v for k,v in plan.items())
    for path,digest in run["files"].items():
        assert sha256((root/path).read_bytes()).hexdigest()==digest
    assert run["image"]=="python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
    if run["check"] in failures:
        assert run["exit"]==1 and "AssertionError" in run["stderr"]
    else:
        assert run["exit"]==0 and run["stdout"] and not run["stderr"]
print("PASS: 13 attempts including 11 successful checks and two preserved checker assertion failures")
