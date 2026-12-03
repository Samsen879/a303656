# Assemble the frozen source overlay

Use the exact common files in [#3173](https://github.com/Samsen879/a303656/commit/4380cfc0a57bb2302d7587f4d3e9f54bb33f6576): check_high_s.py, check_owner35.py and audit_next_sector.py. Use audit_owner33_tag17.py from [#3180](https://github.com/Samsen879/a303656/commit/66532ad093f3509dd5708fcbebf01f5f36396e11), audit_owner32_tag1.py from [#3183](https://github.com/Samsen879/a303656/commit/7141ddada93a769a5d6f1cc3042ab1d0babb3cd2), and audit_owner31_tag1.py plus its receipt from [#3191](https://github.com/Samsen879/a303656/commit/f2b01e852a8b5b1877b5b7efd3a809fac3fd01fd). The internal manifest pins every shared file. Supply the exact original caps and handoff listed in OWNER31-TAG17.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner31-tag17.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
