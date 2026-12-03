# Assemble the pinned replay

The shared `check_high_s.py`, `check_owner35.py`, and `audit_next_sector.py` are unchanged from [#3173](https://github.com/Samsen879/a303656/commit/4380cfc0a57bb2302d7587f4d3e9f54bb33f6576). Place beside them the original `audit_owner33_tag17.py` from [#3180](https://github.com/Samsen879/a303656/commit/66532ad093f3509dd5708fcbebf01f5f36396e11), and `audit_owner32_tag1.py` and its exact receipt from [#3183](https://github.com/Samsen879/a303656/commit/7141ddada93a769a5d6f1cc3042ab1d0babb3cd2). The file OWNER32-TAG17.SHA256 pins every dependency, and the original caps archive and handoff are those listed in OWNER32-TAG17.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner32-tag17.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
