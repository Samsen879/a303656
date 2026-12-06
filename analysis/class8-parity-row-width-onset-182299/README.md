# Exact source assembly

Obtain and assemble the [pinned #2922 source](https://github.com/Samsen879/a303656/tree/9a003260cc4424e583fe96ef3a05330f6f409987/analysis/class8-disjoint-tail-signatures-onset-212282) according to
that increment's README. Then use its exact assembled directory:

```sh
python3 -B assemble.py ASSEMBLED_2922 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B parity_row_order_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler rejects missing or changed source bytes. SHA256SUMS lists
all 108 assembled ordinary files; unchanged historical source is
not duplicated. No raw or nested archives are needed.
