# D13 j=9 mod-73 continuation after #3098

The original signed keys (9809,17) and (1649,1) are excluded.
This leaves 14 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 71 | Through mod 73 | Cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (9809,17) | 1 | 19 | 4 | 12,083 | 5,338 | {31} | 1 |
| (1649,1) | 1 | 6 | 4 | 22,590 | 9,867 | {31} | 1 |

The existing gates leave 34,673 candidates, over the 30,000 cap.
One appended gate at 73 reduces that to 15,205. Every scalar
gcd is 1. The inherited bands contain 99,948,344,726 and
594,538,091,824 signed addresses respectively.

## Replay

Use the native input directory and prior packages from
[the exact #3098 release](https://github.com/Samsen879/a303656/blob/f53f81a261baaec4e28b780539c01276be5e50f7/analysis/d13_j9_compact_original_block31/README.md).
The `--prior-3098` directory supplies its byte-pinned replay,
policy, combined receipt and projection digests. The checker
authenticates previous projections and the exact prior ledger
before retiring the two keys proved in #3098.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078 --prior-3079 /path/to/3079 --prior-3085 /path/to/3085 --prior-3091 /path/to/3091 --prior-3094 /path/to/3094 --prior-3098 /path/to/3098
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only --verify-dir .
```

The product-only command compares the combined receipt and both
canonical projection digests in one independent run. It performs
no individual stock gcds. The original scalar run emitted the
receipt and both projection hashes from the same in-memory
result. No extra arithmetic is needed to derive those hashes.
Full per-key projections can be derived from the combined
receipt with `signed_projection(result, key, collective_sha256)`.

## Mod-73 census and original stock proof

The one sparse pass retains the previous translated gate order
29, 53, 43, 59, 67, 71 and appends 73. It records the exact
post-71 histogram and the allowed-class sum in every live band.
Both E values divide original N, are units at 73, and lie in
domains with the authenticated residual-prime floor.

For the true receiver the trace modulo 73 is
\(T=53e^{-1}-27e\). Both radicands reduce to \(32-T^2\)
at this prime. The 32 allowed nonzero e classes are verified
with the cleared-denominator formula and translated separately
by the actual E of each key. A literal old-gate pass in
(9809,17), band residue 1 at index 5364835600, gives both
radicands 44 modulo 73. This is a nonsquare. The control's
original N/e has nonzero remainder.

All live allocations for both keys require a block-31 factor.
The receipt preserves their full orientation and inherited
coverage records. It authenticates the used stocks and their
exact order and ownership in original N/E. Substituting block
29 for block 31 on the actual singleton band is rejected.
Both domains use the true depth-one mod-17 check.

On a nonunit, the checker retains the address, divides literal
N by e, and tests both original integer squares if that quotient
is integral. No nonunit occurred here. The independent product
replay matches the entire scalar receipt and both projection
digests byte for byte.
