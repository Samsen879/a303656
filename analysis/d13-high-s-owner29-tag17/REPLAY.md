# Replay the original owner-29 tag-17 exclusion

Assemble the inherited overlay described in [#3197](https://github.com/Samsen879/a303656/commit/e9e4d0154f9ba6a16fcd77089b0af704927c80d4), adding its exact audit_owner30_tag17.py and OWNER30-TAG17.receipt.json. All exact dependencies are pinned in OWNER29-TAG17.SHA256. Supply the original caps and handoff pinned in OWNER29-TAG17.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner29-tag17.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
