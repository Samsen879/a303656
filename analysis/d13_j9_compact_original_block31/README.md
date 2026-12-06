# D13 j=9 compact continuation after #3094

The original signed keys (16417,1) and (13073,1) are excluded.
This leaves 16 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 67 | Through mod 71 | Cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (16417,1) | 0 | 17 | 4 | 19,156 | 6,324 | {31} | 1 |
| (13073,1) | 1 | 19 | 4 | 26,973 | 9,138 | {31} | 1 |

All 15,462 scalar gcds are 1, within the 30,000 cap.
The inherited bands cover 59,718,177,099 and 74,993,751,504
original signed addresses, respectively. No gate was added.

## Replay

Use the native input directory and prior packages from
[the exact #3094 release](https://github.com/Samsen879/a303656/blob/77cb3ae5d3abbe69b9b32027d04ac8eb82e55890/analysis/d13_j9_translated_mod71_block33/README.md).
`--prior-3094` supplies the pinned script, continuation, combined
receipt and projection digests. The verifier authenticates and
checks #3091's and #3094's compact projections, then folds the
exact previous ledger before applying the #3094 retirements.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078 --prior-3079 /path/to/3079 --prior-3085 /path/to/3085 --prior-3091 /path/to/3091 --prior-3094 /path/to/3094
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only --verify-dir .
```

The last command uses one independent arithmetic pass to check
the combined bytes and both per-key digest entries. The digest
of the collective receipt is computed once and shared by the
projections. There are no duplicate full key files. The combined
receipt retains complete live and inherited geometry, histograms,
candidate digests and products. `--product-only --key 16417 1`
or `--product-only --key 13073 1` emits the full signed projection
whose SHA-256 appears in the digest file.

## Stock and unit conditions

The native engine uses the order 29, 53, 43, 59, 67, 71.
The mod-71 receiver table is reconstructed from the cleared
radicands and checked against the pinned #3094 table. Each
actual E divides N and is a unit at 71, below the authentic
residual-prime floor. The one-pass exact histogram in every
live band reproduces the post-67 count and its accepted-class
sum gives the post-71 count. The correct depth-one check at 17
is retained for (13073,1).

Every live allocation for both keys requires a prime from
block 31. Its ownership, and all other stock provenance
used by the live and inherited allocations, are authenticated
against the native stock file and exact original N/E.
In residue 1 of (16417,1), substituting block 29 leaves
the singleton (31) and other actual allocations uncovered.
The verifier rejects that substitution and records the omitted
stock hash.

No nonunit occurred. The scalar path retains any nonunit
and checks the literal N/e and both original integer squares
if integral. The product-only path checks exact products
independently and reconstructs the scalar receipt from their
unit gcds. No full progression scan or earlier candidate replay
is used.
