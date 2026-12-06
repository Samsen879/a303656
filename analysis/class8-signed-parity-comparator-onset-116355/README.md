# Exact source assembly

Obtain and assemble the [pinned #2927 source](https://github.com/Samsen879/a303656/tree/ac9e5ca4edab075dba711b151858ebb687bda690/analysis/class8-parity-row-width-onset-182299) according to
that increment's README. Then use its exact assembled directory:

```sh
python3 -B assemble.py ASSEMBLED_2927 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B signed_parity_compare_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler rejects missing or changed source bytes. SHA256SUMS lists
all 117 assembled ordinary files; unchanged historical source is
not duplicated. No raw or nested archives are needed.
