# Assemble the exact replay

Use these original shared inputs: `check_high_s.py`, `check_owner35.py`, and `audit_next_sector.py` from [#3173](https://github.com/Samsen879/a303656/commit/4380cfc0a57bb2302d7587f4d3e9f54bb33f6576); `audit_owner33_tag17.py` from [#3180](https://github.com/Samsen879/a303656/commit/66532ad093f3509dd5708fcbebf01f5f36396e11); `audit_owner32_tag1.py` from [#3183](https://github.com/Samsen879/a303656/commit/7141ddada93a769a5d6f1cc3042ab1d0babb3cd2); and `OWNER32-TAG17.receipt.json` from [#3187](https://github.com/Samsen879/a303656/commit/23f0205f659779861cf409c795ef005b9046858c). The internal manifest pins every shared file. Supply the actual caps and handoff named in OWNER31-TAG1.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner31-tag1.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
