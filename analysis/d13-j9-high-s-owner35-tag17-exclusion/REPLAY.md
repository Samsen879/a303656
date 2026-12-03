# Current exact inputs

The earlier one-prime reduction is published at [#3165](https://github.com/Samsen879/a303656/commit/1f0739dbea3321160177e0a1657667fc3c20f785). Its exact `check_high_s.py` is already included here, so no patch application is needed. Supply the pinned original caps archive and handoff named in OWNER35.md. The checker reads only fixed archived Python constants as data, never executing archive code. In the full command below the second CRT wheel must give the identical filtered indices for every selected lane.

```sh
sha256sum -c SHA256SUMS.txt
bash replay-owner35.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```

Only owner 35 / tag 17 is certified excluded. The other eleven owner/tag projections are inventories, not exclusions.
