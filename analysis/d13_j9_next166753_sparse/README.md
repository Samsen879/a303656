# Post-3033 bounded pass on the original j=9 keys

The source state is [#3033 at 678122d](https://github.com/Samsen879/a303656/commit/678122d17140f41790d4c2ba4cf21234da04596c)
with the exact post-transfer map from #3031. The replay records
all 50 open keys in that source state. It orders the map by the
number of retained signed AP addresses and counts the first three
keys exactly before choosing scalar stock tests.

| Key | Retained AP addresses | Nine gates | All checked modular gates | This result |
|---|---:|---:|---:|---|
| (166753,17) | 1,469,828,598 | 23,929 | 18,921 | Complete exclusion |
| (951473,1) | 1,545,592,960 | 25,121 | 19,960 | Count only |
| (951473,17) | 1,545,592,960 | 25,296 | 20,016 | Count only |

Any two of the three require at least 38,881 scalar stock tests.
The exact 30,000 budget admits only the first key under this
shortlist rule. The remaining 47 keys have metadata-only rows.
A row beyond the one-period wheel limit records this separately.
The shortlist does not decide whether other pairs of keys fit.

All 18,921 selected products have unit gcd with block 31.
The sole surviving allocations are (31) and (31,31). Thus the
original `(166753,17)` signed key is excluded, leaving 49 of the
50 open keys in this pinned source state.

## Replay

Use the public pins in [INPUTS.md](INPUTS.md) with Python 3.11+
and its standard library.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/public-inputs | cmp receipt.json -
```

[PROOF.md](PROOF.md) preserves the literal `N/e`, signed height,
both exact square equations, and the original mod-17 gate at
valuation two. A genuine signed in-height control passes all
necessary gates and fails the exact original quotient. A second
in-height control fails the depth-two lower square at 17.
No native progression scan or older stock replay is needed.
