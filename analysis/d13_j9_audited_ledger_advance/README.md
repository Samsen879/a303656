# D13 j=9 audited ledger advance after #3059

This run excludes precisely (318257,17) and (149873,17). There
are 34 open keys in the original 74-key ledger.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 53 | Through mod 43 | Cover | Product gcd |
|---|---:|---:|---:|---:|---:|---:|---:|
| (318257,17) | 1 | 14 | 0 | 21,518 | 7,897 | {31} | 1 |
| (149873,17) | 0 | 8 | 104 | 26,236 | 9,821 | {30} | 1 |

All 17,718 scalar stock gcds are 1. No gate was added. The
live signed progression totals before square gates are 10,781,788,867
and 13,082,987,775. The 104 inherited bands in the latter key
account for another 170,078,841,077 signed addresses.

## Pinned inputs and replay

Use the same compact native input directory named in
[the immutable #3059 package](https://github.com/Samsen879/a303656/blob/fd450f7bbdf1a590ee185e00951e71cecff76214/analysis/d13_j9_input_driven_cover/README.md).
Each `--prior-*` argument supplies the indicated package. For #3059
the adapter authenticates its original source, input plan and closure
receipt. It calls the existing mathematical helpers from the
pinned packages without rerunning their scalar tests.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059
python3 -B advance.py "$@" --count-only
python3 -B advance.py "$@" --product-only | cmp receipt.json -
python3 -B advance.py "$@" | cmp receipt.json -
```

## Ledger and arithmetic reuse

The #3059 entry point verifies a fixed 38-key baseline. The adapter
inserts one call in memory immediately after that guard. Removing
the inserted line recovers the exact pinned engine bytes. Source
and adapted hashes both appear in the receipt. Band geometry,
valuation gates, sparse joins, admission, cover selection, literal
quotient, square checks and both stock replay modes are unchanged.

The ledger step retires exactly (222241,1) and (443713,17) from
the published #3059 receipt. It requires each retired row to have
complete live band and group candidate counts, unit product gcds,
and no scalar nonunits or unresolved hits. It preserves the order
of all remaining keys and records digests of both ordered lists.
The resulting 36-key input feeds the existing selector. The ledger
reducer rejects a damaged band gcd or duplicate retired key.

The first key uses the existing depth-one mod-17 check. At this
depth the trace is computed modulo 17 cubed and the upper
radicand read after division by 17 squared. The second key uses
the unit trace at 17. Both translate the same authenticated unit
gates at 29, 53 and 43 using their actual denominators.

All surviving allocations for the first key contain block 31.
The second is a block-30 singleton. Both covers use stocks
already supported by the engine. The literal original dividend
and stock ownership criteria are verified. On a nonunit the
same engine tests N/e exactly and then both integer squares
when the division succeeds, retaining any unresolved hit.

The product-only route independently evaluates the modular band
products and reconstructs every scalar stream from their unit
gcds. It reproduces the entire scalar receipt byte for byte.
