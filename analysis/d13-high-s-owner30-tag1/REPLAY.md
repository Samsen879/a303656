# Replay the original owner-30 tag-1 exclusion

Assemble the inherited overlay described in [#3201](https://github.com/Samsen879/a303656/commit/1ff769ca796e2616d6d97488771381aae8da1391), adding its exact audit_owner29_tag17.py and OWNER29-TAG17.receipt.json. All exact dependencies are pinned in OWNER30-TAG1.SHA256. Supply the original caps and handoff in OWNER30-TAG1.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner30-tag1.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
