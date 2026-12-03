# Assemble the exact replay

Place the three shared files `check_high_s.py`, `check_owner35.py` and `audit_next_sector.py` from the pinned [#3173 proof folder](https://github.com/Samsen879/a303656/tree/4380cfc0a57bb2302d7587f4d3e9f54bb33f6576/analysis/d13-j9-high-s-owner35-tag1-exclusion) beside these files. Add `audit_owner33_tag17.py` and `OWNER33-TAG17.receipt.json` from the pinned [#3180 proof folder](https://github.com/Samsen879/a303656/tree/66532ad093f3509dd5708fcbebf01f5f36396e11/analysis/d13-j9-high-s-owner33-tag17-exclusion). The exact original data files are listed in OWNER32-TAG1.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner32-tag1.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
