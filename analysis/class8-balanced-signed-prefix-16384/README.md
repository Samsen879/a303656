# Exact public replay
Use the [#2962](https://github.com/Samsen879/a303656/tree/8264238d37e2731f1b3f561be5b7051e4739337e/analysis/class8-deviation-fibre-prefix-17668) subtree in the child directory `a303656-deviation-fibre-prefix`. The README there links the exact #2955 source and its three other dependencies, all in the same common parent. Preserve every ordinary source manifest.
```sh
sha256sum -c SHA256SUMS.txt
python3 -B verify_balanced.py COMMON_PARENT | cmp - ROOT_REPLAY.txt
```
The verifier validates all dependency hash pins; no raw archive is needed.
