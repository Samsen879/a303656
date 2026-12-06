# Original D13 j=9 continuation after #3110

The original signed keys (13073,17) and (3281,17) are excluded.
Ten of the 74 signed keys in this fixed-U scope remain open.

| Key | Live bands | Inherited whole bands | Through 73 | Through 97 | Unit cover groups |
|---|---:|---:|---:|---:|---:|
| (13073,17) | 88 | 52 | 18,508 | 3,874 | 4 |
| (3281,17) | 88 | 52 | 73,048 | 15,077 | 5 |

Both keys use the original depth-one mod-17 rule. The live and
fully inherited address counts are respectively 1,649,862,533,095
and 974,918,769,557 for the first key, and 6,573,804,600,784
and 3,884,520,900,463 for the second. All 18,951 scalar stock
gcds were 1. All 176 live-band products and nine group products
gave unit gcds. The scalar run independently recomputed each
product by reducing at every multiplication and matched the
entire stock receipt. The measured local run was 36.6 seconds.

## Native scope and new gate

The wrapper authenticates the prior chain, ending at
[the exact #3110 source and manifest](https://github.com/Samsen879/a303656/tree/39c4e50761baa8104e2f75a5a6f0cfc0b53c55fa/analysis/d13_j9_post3105_stock31).
It retains the original signed inclusive height and allocation geometry
and admits the batch only if the exact final count is within 30,000.
The existing ordered translated gates 29, 53, 43, 59, 67, 71, 73
leave 91,556 candidates. The only additional gate is 97.

Write e = E u and, on any actual divisor e of the original N,
write T = g (N/e) - 13 H e. Each true E divides N and is a unit
at 97. The authenticated residual-prime floor 296,728,550,909
makes a possible u a unit at 97 as well. In the native receiver,
N is 0 modulo 97, 13 H is 32, and the two square constants are
23 and 40. Both 23 - (32 e)^2 and 40 - (32 e)^2 must be square
residues. The independently reconstructed receiver table has
20 of the 96 unit classes. The receipt stores the exact per-band
histogram before the new gate. A real in-band address of (13073,17)
passes all earlier gates but gives residues (12,29), which fail this
test. That address has nonzero N mod e.

Each live band has a stock cover hitting every actual active
allocation. The covers are grouped by identical block sets.
Both keys verify exact ownership in N/E for the original blocks
29, 30, 31, 32, 33 and 35, and verify their pinned order certificates.
In (13073,17), residue 1, each of the six individual cover deletions
exposes an actual singleton allocation of the deleted block. The
short readback checks those missing allocations and reads the
deleted stock digests from the pinned native input. Any scalar
nonunit would enter divmod(N,e); an integral quotient would trigger
both literal integer-square tests. There were no nonunits.

## Replay

Use the same public native inputs as #3110; the paths supplied to
the flags below are the directories containing each prior package.
The previous manifest provides the chain from #3035 through #3110.
Only source and concise combined evidence are included here. Build
the native census locally with a C++20 compiler that supports
unsigned __int128.

```sh
sha256sum -c SHA256SUMS
g++ -std=c++20 -O3 -Wall -Wextra census.cpp -o census
set -- --inputs /path/to/native-inputs \
  --prior-3035 /path/to/3035 \
  --prior-3038 /path/to/3038 \
  --prior-3041 /path/to/3041 \
  --prior-3044 /path/to/3044 \
  --prior-3048 /path/to/3048 \
  --prior-3052 /path/to/3052 \
  --prior-3056 /path/to/3056 \
  --prior-3059 /path/to/3059 \
  --prior-3061 /path/to/3061 \
  --prior-3063 /path/to/3063 \
  --prior-3068 /path/to/3068 \
  --prior-3073 /path/to/3073 \
  --prior-3078 /path/to/3078 \
  --prior-3079 /path/to/3079 \
  --prior-3085 /path/to/3085 \
  --prior-3091 /path/to/3091 \
  --prior-3094 /path/to/3094 \
  --prior-3098 /path/to/3098 \
  --prior-3105 /path/to/3105 \
  --prior-3110 /path/to/3110
python3 -B replay.py "$@" --product-only --verify-dir .
python3 -B verify_projections.py --inputs /path/to/native-inputs
```

The product replay reconstructs the candidate bands and regenerates
the receipt and both signed digests. The native census checks each
band in opposite CRT traversal orders and compares complete counts,
histograms and ordered survivors. The inherited Python count join
checks the starting cardinality in every band. The historical Python
sift independently checks a complete 50,000,000-index prefix per key
and the code tests direct coordinates at every live band boundary
and around its first survivor when one exists. Candidate generation
is a sparse CRT join, with no raw signed progression scan.

Omit the mode flag to replay the scalar path and its independent
modular products. Use --count-only to skip stock tests. The short
readback uses only stocks.json and singleton-replay.py from the native
input directory. It recomputes the two signed projection digests,
signed endpoints, stock ownership, group folds and deletion controls
from the fixed combined receipt. Add --key 13073 17 or --key 3281 17
to export the corresponding canonical projection bytes without
regenerating the candidate set.

## Exact public receipt transport

The full canonical receipt is supplied as four flat ASCII text parts because
the raw JSON is above the standard GitHub content readback threshold. Only
this one JSON receipt is compressed, with no nested files. Before running the
replay above:

```sh
sha256sum -c TRANSPORT-SHA256SUMS.txt
python3 -I -B unpack_receipt.py
sha256sum -c SHA256SUMS
```
