# D13 j=9 mixed-stock continuation after #3068

The original signed keys (443713,1) and (110993,1) are excluded.
This leaves 28 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 43 | Through mod 59 |
|---|---:|---:|---:|---:|---:|
| (443713,1) | 0 | 60 | 52 | 24,697 | 8,354 |
| (110993,1) | 1 | 19 | 4 | 31,387 | 10,731 |

The exact combined stock count is 19,085, within the 30,000 cap.
All scalar gcds and all band and group product gcds equal 1.
The inherited bands cover 28,723,776,572 and 8,832,929,224
signed addresses respectively. No new prime was added.

## Replay

Start from [the exact #3068 package](https://github.com/Samsen879/a303656/blob/2873337939ace1136df074d6c8535d7431b40bad/analysis/d13_j9_continuation_prime59/README.md).
Use the original native inputs and its prior packages. The
`--prior-3068` directory supplies the SHA-pinned replay, policy,
collective receipt and both signed receipts. Each signed prior
receipt must equal its projection from the collective record.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" --product-only --key 443713 1 | cmp key_443713_1.json -
python3 -B replay.py "$@" --product-only --key 110993 1 | cmp key_110993_1.json -
```

Without a mode flag the script repeats the scalar tests for the
two new signed keys. The product-only path uses independent
incremental modular products and performs no per-candidate gcds.

## Ledger and intermediate mod-59 counts

The previous fold is reused and must equal the exact input ledger
recorded by #3068. The appended receipt retires (166753,1) and
(9809,1). The resulting ordered ledger contains 30 open keys.
Only the next two keys are traversed, using the pinned engine
and its sparse CRT joins. No prior candidate enumeration or
stock arithmetic is repeated.

The receiver table at 59 is rebuilt independently with the
denominator-cleared radicands and matched to both pinned #3068
translations. Each current E divides the original N and is a
unit at 59. Each live band's actual histogram after 43 must sum
to the preceding count, and its accepted-class sum must equal
the post-59 count. The receipt also folds the intermediate
histograms across each whole key. At 17 the second key uses
the authenticated depth-one trace and scaled upper radicand.

## Actual stock groups and isolated adverse control

| Key | Blocks in cover | Live bands | Exact stock tests | Product gcd |
|---|---|---:|---:|---:|
| (443713,1) | 29, 30, 31, 32, 33, 35 | 1 | 141 | 1 |
| (443713,1) | 29, 32 | 13 | 1,754 | 1 |
| (443713,1) | 30, 33 | 7 | 1,008 | 1 |
| (443713,1) | 33 | 39 | 5,451 | 1 |
| (110993,1) | 31 | 19 | 10,731 | 1 |

In actual band residue 1 of (443713,1), the surviving allocations
include a singleton for each of the six blocks. Deleting any one
from the cover leaves its singleton uncovered, even with the other
five present. The checker runs all six deletions through the
same cover validator and records every missing allocation.

The stock tests bind each cover to the exact N/E and original
signed domain. A nonunit would retain the address and trigger
literal N/e and both integer square checks when integral. There
were no nonunits. Each per-key receipt retains all live and
inherited orientation records and binds to the collective hash.
