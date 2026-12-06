# Exact source assembly

Obtain and assemble the [pinned #2941 source](https://github.com/Samsen879/a303656/tree/4d05f77d773019b366e55716d08aa0b2c35b90e3/analysis/class8-common-order-onset-50772), then use its exact assembled directory.

```sh
python3 -B assemble.py ASSEMBLED_2941 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS.txt
python3 -B quotient_control.py | cmp - QUOTIENT_REPLAY.txt
python3 -B shared_residual_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler checks all 143 ordinary files. Unchanged historical
files are not duplicated. No raw or nested archives are needed.
