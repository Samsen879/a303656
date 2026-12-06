# Exact replay overlay

Use the exact four prerequisites listed in OWNER33-TAG17.SHA256. The common files `check_high_s.py`, `check_owner35.py` and `audit_next_sector.py` are in the pinned [#3173 proof folder](https://github.com/Samsen879/a303656/tree/4380cfc0a57bb2302d7587f4d3e9f54bb33f6576/analysis/d13-j9-high-s-owner35-tag1-exclusion); `OWNER33-TAG1.receipt.json` is in the pinned [#3176 proof folder](https://github.com/Samsen879/a303656/tree/3c664031559321a5661d32ee398ce55d5b82227c/analysis/d13-j9-high-s-owner33-tag1-exclusion). Supply the exact original caps and height handoff named in OWNER33-TAG17.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner33-tag17.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
