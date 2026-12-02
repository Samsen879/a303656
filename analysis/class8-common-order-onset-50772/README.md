# Exact source assembly

Obtain and assemble the [pinned #2938 source](https://github.com/Samsen879/a303656/tree/bf9ad05576b1070702067fb7384946058225e968/analysis/class8-symmetric-r1-onset-55669) according to
that increment's README. Then use its exact assembled directory:

```sh
python3 -B assemble.py ASSEMBLED_2938 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B common_order_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler rejects missing or changed source bytes. SHA256SUMS lists
all 132 assembled ordinary files; unchanged historical source is
not duplicated. No raw or nested archives are needed.
