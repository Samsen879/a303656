# Exact source assembly

Obtain and assemble the [pinned #2911 source](https://github.com/Samsen879/a303656/tree/88bb4741e99d2fbc7ddd538653e12347e487d74b/analysis/class8-first-digit-near-tail-onset-233281) according to
that increment's README. Then use its exact assembled directory:

```sh
python3 -B assemble.py ASSEMBLED_2911 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B optional_tail_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler rejects missing or changed source bytes. SHA256SUMS lists
all 95 assembled ordinary files; unchanged historical source is
not duplicated. No raw or nested archives are needed.
