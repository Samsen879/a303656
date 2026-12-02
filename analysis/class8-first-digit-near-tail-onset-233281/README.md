# Exact source assembly

Obtain and assemble the [pinned #2905 source](https://github.com/Samsen879/a303656/tree/0b4ecfac7ffad59610e327ef150637c4522e46ae/analysis/class8-first-geometry-joint-onset-378560) according to
that increment's README. Then use its exact assembled directory:

```sh
python3 -B assemble.py ASSEMBLED_2905 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B first_digit_tail_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler rejects missing or changed source bytes. SHA256SUMS lists
all 88 assembled ordinary files; unchanged historical source is
not duplicated. No raw or nested archives are needed.
