# D13 j=9 input-driven stock-cover replay after #3056

The two smallest original open keys are excluded. This leaves
36 open in the original 74-key scope.

| Key | Mod-17 depth | Inherited bands | Live bands | Through mod 53 | Through mod 43 | Stock cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (222241,1) | 2 | 104 | 8 | 17,644 | 6,489 | {30} | 1 |
| (443713,17) | 0 | 4 | 17 | 18,789 | 7,056 | {31} | 1 |

The exact original live address totals before square gates are
8,822,794,295 and 9,390,465,419. The wholly inherited bands contain
114,696,325,830 and 2,209,521,274 signed addresses, respectively.
All 13,545 scalar gcds are 1. No additional unit prime was needed.

## Inputs and replay

Use the compact public native inputs and pinned predecessor files in
[the immutable #3056 source](https://github.com/Samsen879/a303656/blob/75e87bd4c609526b75b59a12cf36723983299708/analysis/d13_j9_693617_17_full_multicover/README.md).
Every prior directory supplies its named receipt and, where used, the
byte-pinned replay module. The checker imports mathematical helpers
without rerunning earlier stock tests.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" | cmp receipt.json -
```

The default `plan.json` binds the pinned ledger, shortlist size,
scalar cap, and ordered translated primes. Keys, address counts, stock
choices and band groups are derived from authenticated inputs. An
alternate policy is supplied through `--plan`. A 6,500-test budget
admits the first key for 6,489 tests and leaves the second open
over budget in count-only mode. The tool requires authenticated
unit gate premises for the selected extra primes and supports
the verified mod-17 depths zero, one and two.

## Per-band proof

The verifier independently reconstructs each active orientation's
exact original signed progression and any prior-cover blocks,
including covered orientations inside partially live bands.
For every occupied band it gives the original first and last
addresses, the inherited prefix if present, and the live tail
if present. The recorded partition accounts for every address
in the archived order projection. Each live cover intersects
every live orientation even if some orientated progression starts
later in the band. The stock product for that cover therefore
has nonunit gcd with any genuine residual factor product in the
band. The cover can vary by band, and bands sharing the same cover
are folded into one exact product record.

The adverse control uses actual residue 20 for (222241,1). Its only
live allocation is the singleton block 30. Substituting the
authenticated but irrelevant block 29 raises an uncovered-allocation
error before any stock check.

Opposite sparse CRT joins, a separate count, exact residue
histograms, and bounded direct-coordinate controls check selection
within every live band. Actual denominators and the authenticated
residual-prime floor justify the translated unit gates. The true
receiver and the two original seven-row anchors are reconstructed
with their signed Gaussian identities, heads, height and exact
row and inert checks. At depth two, the code independently
multiplies each original radicand by the unit square of the
reduced local denominator to check the necessary mod-17 residues.

For admitted keys the checker verifies ownership of the stock
union in the literal original N/E. Each scalar nonunit would
be retained, then tested with literal N/e and both integer
radicands when the division is exact. Any survivor stays open.
The scalar mode folds exact integer band products. The
product-only mode reproduces them with incremental modular
multiplication. Unit gcd in the product-only mode proves all scalar
gcds are 1 and permits reconstructing the entire receipt
without repeating its individual gcd tests.
