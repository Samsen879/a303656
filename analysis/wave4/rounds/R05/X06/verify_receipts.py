"""Verify that the nine R05 component receipts match the pinned checker bytes."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parent
review = json.loads((root/"review.json").read_text())
runs = [json.loads(line) for line in (root/"REPLAY.jsonl").read_text().splitlines()]
expected = {"s1_margins", "s2_scalar", "s2_native", "s2_cofactor", "s2_cutoff",
            "s3_pairing", "s3_head", "s5_premise", "s5_phases"}
assert len(review) == len(runs) == len(expected)
assert {item["check"] for item in review} == expected
for item, run in zip(review, runs, strict=True):
    assert all(run[key] == value for key, value in item.items())
    for path, digest in item["files"].items():
        assert sha256((root/path).read_bytes()).hexdigest() == digest
    assert run["image"] == "python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016"
    assert run["exit"] == 0 and run["stdout"] and not run["stderr"]
    assert 0 <= run["elapsed_seconds"] <= 20
starts = [datetime.fromisoformat(run["started_utc"]) for run in runs]
assert starts == sorted(starts)
assert (starts[-1]-starts[0]).total_seconds() + runs[-1]["elapsed_seconds"] <= 30*60
print("PASS: nine pinned successful component receipts within the verification budget")
