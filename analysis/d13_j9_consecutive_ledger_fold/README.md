# D13 j=9 consecutive ledger fold after #3061

The original signed keys (18721,17) and (16417,17) are excluded.
There are 32 open keys in the original 74-key scope.

| Key | Live bands | Inherited bands | Through mod 53 | Through mod 43 | Stock cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (18721,17) | 1 | 20 | 26,281 | 9,733 | {31} | 1 |
| (16417,17) | 1 | 20 | 29,676 | 11,093 | {31} | 1 |

All 20,826 scalar stock gcds were 1, within the 30,000 cap.
The 20 inherited bands account for 261,843,201,061 signed
addresses in the first key and 298,590,885,492 in the second.
No additional translated gate was needed.

## Pinned inputs and replay

Start from [the immutable #3061 package](https://github.com/Samsen879/a303656/blob/cefb860bab290dc1027ddd1b105f6b87d5943462/analysis/d13_j9_audited_ledger_advance/README.md).
Use its compact native inputs and prior packages. The new
`--prior-3061` directory supplies its pinned source, delta and receipt.
`ledger_chain.json` declares the ordered receipts and bounded policy.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061
python3 -B fold.py "$@" --count-only
python3 -B fold.py "$@" --product-only | cmp receipt.json -
python3 -B fold.py "$@" | cmp receipt.json -
```

## Audited consecutive closures

The same #3061 adapter inserts a single in-memory ledger call
into the byte-pinned #3059 engine, directly after its authenticated
38-key guard. The new call folds the exact #3059 and #3061
receipts in one invocation. The native engine is read from
its pinned original file. Its geometry, candidate and stock
functions are reused verbatim.

The sequence is 38 to 36 to 34 open keys, retiring four keys.
The two receipts record 31,263 cumulative stock tests. Those
tests are only authenticated as prior evidence. They do not
enter the new stock-test budget. For each step the fold verifies
the immutable receipt identity, predecessor, first policy,
receiver domain, complete unit closure and ordered key digests.
The #3061 receipt's recorded input audit must match the computed
#3059 transition. It also checks for duplicate retirement and
conservation of the cumulative retired count.

The same fold rejects reversed receipt order, omission of the
last receipt, and replacement of the last receipt with the first.
The valid audit and the three observed rejection reasons are
in the receipt.

## Stock and valuation scope

Both actual denominators are units at 17 and at the existing
translated primes 29, 53 and 43. For both keys the surviving
allocations are (31) and (31,31), so block 31 is a mandatory
cover. The argument uses divisibility by a prime in that stock
and needs no assumption about multiplicity in the repeated-block
allocation. The engine authenticates the actual stock in N/E.
Any nonunit is retained and checked with the literal N/e and
then both exact integer radicands when the division is integral.

The scalar path folds exact integer products by band. The
product-only path uses independent incremental modular
multiplication and proves all scalar gcds are 1 from its unit
product gcds. It reproduces the scalar receipt byte for byte.
