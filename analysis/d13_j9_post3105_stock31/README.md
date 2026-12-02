# D13 j=9 continuation after #3105

The original signed keys (1649,17) and (3281,1) are excluded.
This leaves 12 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 71 | Through mod 73 | Cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (1649,17) | 1 | 6 | 4 | 22,966 | 10,111 | {31} | 1 |
| (3281,1) | 1 | 19 | 4 | 36,111 | 15,664 | {31} | 1 |

All 25,775 scalar gcds were 1. The inherited bands cover
594,538,091,823 and 298,809,300,035 signed addresses. No new
prime was required.

## One-command product replay

Use the native inputs and prior packages from
[the published #3105 head](https://github.com/Samsen879/a303656/blob/cc79d13c3dc021b696dd9703aecadd17d654f6ac/analysis/d13_j9_original_mod73_stock/README.md).
`--prior-3105` supplies its byte-pinned replay, continuation,
combined receipt and projection digests. The local preflight
is a cross-check for this run and is not a replay dependency.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078 --prior-3079 /path/to/3079 --prior-3085 /path/to/3085 --prior-3091 /path/to/3091 --prior-3094 /path/to/3094 --prior-3098 /path/to/3098 --prior-3105 /path/to/3105
python3 -B replay.py "$@" --product-only --verify-dir .
```

The final command regenerates the full combined receipt and
compares both signed projection digests in one run. It performs
no per-address gcds. `--count-only` gives the exact scope and
counts. Omitting the mode flag performs the scalar tests and
compares their output with independent modular products on the
same reconstructed candidates. This dual in-memory comparison
passed before the scalar receipt and both digests were emitted.

## Original coverage and controls

The #3105 receipt must match the exact linked input ledger
before both published retirements are applied. The code rebuilds
only the next two keys. In the final scalar run the signed
phases, exact candidate counts, inherited bands, each live
candidate digest and stock provenance matched the local
count-only preflight.

The translated gates through 73 stay in their existing order.
The independently reconstructed mod-73 table is matched to
#3105. Each real E divides original N and is a unit at 73,
below the residual-prime floor. The exact per-band histogram
reproduces every post-71 count and post-73 accepted total.
Both keys use the authenticated depth-one check at 17.

All live allocations require a factor from block 31. The
native file, stock hashes and orders, complete cover and exact
ownership in N/E are verified. In residue 1 of (3281,1),
using block 29 in place of block 31 leaves the actual singleton
(31) uncovered. The validator rejects the substitution and
records the omitted stock hash. A stock hit would trigger
literal N/e and then both integer-square tests when integral.
There were no nonunits in this run.

One combined receipt holds all live and inherited geometry,
stock products, scalar streams and candidate digests. The
per-key projections are stored as hashes. Their complete
canonical bytes can be derived from the already verified
combined receipt with `signed_projection` and its SHA-256,
with no arithmetic rerun.
