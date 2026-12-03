# Assemble the cold replay

Place the exact `check_high_s.py`, `check_owner35.py`, `audit_next_sector.py`, and `OWNER35-TAG1.receipt.json` from [the immutable #3173 proof folder](https://github.com/Samsen879/a303656/tree/4380cfc0a57bb2302d7587f4d3e9f54bb33f6576/analysis/d13-j9-high-s-owner35-tag1-exclusion) beside these files, then supply the exact original caps and height handoff named in OWNER33-TAG1.md. The separate OWNER33-TAG1.SHA256 manifest checks the complete overlay including these prerequisites.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner33-tag1.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
