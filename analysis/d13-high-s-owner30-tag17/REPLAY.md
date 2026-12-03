# Replay the original owner-30 tag-17 exclusion

Assemble the inherited source overlay as described in [#3194](https://github.com/Samsen879/a303656/commit/53bffdead48c3df43cb44c42aa93fb650732ac5b), retaining its exact OWNER31-TAG17.receipt.json and the six Python dependencies pinned in OWNER30-TAG17.SHA256. Supply the exact original caps archive and handoff pinned in OWNER30-TAG17.md. The receipt verifies the inherited fixed-U j=9 high-s one-prime sector only.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner30-tag17.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
