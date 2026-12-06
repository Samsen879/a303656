# Replay inputs

The frozen dependencies are supplied verbatim from the one-prime normal form [#3165](https://github.com/Samsen879/a303656/commit/1f0739dbea3321160177e0a1657667fc3c20f785) and the original inventory and tag-17 result [#3169](https://github.com/Samsen879/a303656/commit/c359dbba9878c3a94ab051293ade6c359d9a4052). No further patch application is needed in this directory. Supply the pinned caps and handoff named in OWNER35-TAG1.md.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-owner35-tag1.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
