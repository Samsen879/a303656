# D13 j=9 compact continuation after #3073

The original signed keys (40801,1) and (74593,1) are excluded.
This leaves 26 open keys in the original 74-key scope.

| Key | Live bands | Inherited bands | Through mod 43 | Through mod 59 | Stock cover | Product gcd |
|---|---:|---:|---:|---:|---|---:|
| (40801,1) | 8 | 104 | 36,190 | 12,331 | {30} | 1 |
| (74593,1) | 17 | 4 | 41,716 | 14,215 | {31} | 1 |

The combined 26,546 stock tests are within the 30,000 cap. All
scalar gcds were 1. No additional prime was used. The inherited
bands account for 624,745,132,445 and 13,143,234,800 original
signed addresses, respectively.

## Replay

Use the compact native input directory and prior packages from
[the exact #3073 source](https://github.com/Samsen879/a303656/blob/e024d5db3869e381b0309e8ac069797853306a06/analysis/d13_j9_mixed_six_stock_cover/README.md).
The `--prior-3073` directory supplies its pinned script, policy,
collective receipt and both signed receipts. Those two files are
authenticated against the collective row before the fold advances.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" --product-only --projection-digests | cmp projection_digests.json -
```

To emit a complete canonical per-key projection, add
`--product-only --key 40801 1` or `--product-only --key 74593 1`
and compare the SHA-256 to `projection_digests.json`. The combined
receipt contains every live and inherited orientation record and
the stock products. No duplicate per-key files are needed.

## Exact scope and unit translation

The pinned ledger fold must reproduce #3073's exact input ledger.
The appended #3073 closure retires (443713,1) and (110993,1),
taking 30 open keys to 28. The engine then visits only the next
two keys. It preserves original inclusive signed bounds, allocations,
inherited covers and the exact receiver dividend.

The same authenticated mod-59 receiver table is reconstructed
from both cleared radicands. Each actual denominator divides N
and is a unit at 59. The residual-prime floor applies. The
translated exact histogram in each live band counts all post-43
candidates and recomputes the accepted-class total. Both keys
also use the unit-at-17 formula.

On the actual (40801,1) address u=3355712400864762340223329,
band residue 20 and index 16537464, the correct e residue at 59
is 43 and the radicands are (49,29), both squares modulo 59.
Using the (74593,1) translation instead reads e residue 21 and
produces (15,54), with 54 a nonsquare. It would reject this
genuine projected address. The literal N/e remainder is nonzero.

The first key's live allocation is the singleton block 30.
Every live allocation of the second key requires a block-31
prime, including the repeated-block case. Each cover is bound
to exact stock ownership in the original dividend. A nonunit
would trigger exact N/e and both original integer-square tests
if integral. The independent product path reproduces the full
scalar stream and combined receipt with gcd 1 in every live band.
