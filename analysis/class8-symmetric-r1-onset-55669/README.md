# Exact source assembly

Obtain and assemble the [pinned #2933 source](https://github.com/Samsen879/a303656/tree/e7b7ee868cf39c9e11a409b7293096ff95d4d521/analysis/class8-signed-parity-comparator-onset-116355) according to
that increment's README. Then use its exact assembled directory:

```sh
python3 -B assemble.py ASSEMBLED_2933 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B symmetric_linear_compare_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler rejects missing or changed source bytes. SHA256SUMS lists
all 126 assembled ordinary files; unchanged historical source is
not duplicated. No raw or nested archives are needed.
