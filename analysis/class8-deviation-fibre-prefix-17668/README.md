# Replay from public immutable sources
Use the exact [#2955 source](https://github.com/Samsen879/a303656/tree/0571451cc33de8e93ded7e98639a5bc0d329b505/analysis/class8-joint-unequal-shift-onset) as the child directory `a303656-joint-pair-budget` in a common parent. That increment's replay instructions identify and link the other three exact sibling dependencies: `a303656-shared-residual` (#2952), `a303656-effective-pair-ledger` (#2847), and `a303656-class8-onset` (#2863).

```sh
sha256sum -c SHA256SUMS.txt
python3 -B verify_prefix.py COMMON_PARENT | cmp - ROOT_REPLAY.txt
```

No raw archives, third-party packages, or network connections are needed once these exact ordinary files are assembled.
