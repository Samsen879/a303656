# Exact source assembly

Obtain and assemble the [pinned #2916 source](https://github.com/Samsen879/a303656/tree/0dd80953b6d25a2c67ffbdf1c83ac5e0a4af7d56/analysis/class8-optional-tail13-onset-227626) according to
that increment's README. Then use its exact assembled directory:

```sh
python3 -B assemble.py ASSEMBLED_2916 NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B disjoint_tail_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler rejects missing or changed source bytes. SHA256SUMS lists
all 101 assembled ordinary files; unchanged historical source is
not duplicated. No raw or nested archives are needed.
