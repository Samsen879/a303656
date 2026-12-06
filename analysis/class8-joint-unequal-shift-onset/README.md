# Replay from exact public sources
Create a common parent directory. Assemble [#2952](https://github.com/Samsen879/a303656/tree/50f18e4e0f161d1bd3c81f340669e6bb199caace/analysis/class8-shared-residual-onset-24977) into its child named `a303656-shared-residual`. Put the exact ordinary files from [#2847](https://github.com/Samsen879/a303656/tree/7893cf39dac3cbde85cb23e86c667b197360842e/analysis/explicit-unequal-shift-pair-error-ledger) in `a303656-effective-pair-ledger`, and from [#2863](https://github.com/Samsen879/a303656/tree/e1ae490e76eab2aa512dcceebabf0ef25b8c5401/analysis/class8-finite-stability-and-uniform-support-onset) in `a303656-class8-onset`. Keep each source manifest with its directory. Then run:
```sh
sha256sum -c SHA256SUMS.txt
python3 -B verify_joint.py COMMON_PARENT | cmp - ROOT_REPLAY.txt
```
The verifier checks all three pinned manifests and source contents. The standalone translated-prefix cancellation tool also runs with `python3 -B pair_budget.py`.
