# Original D13 j=9 continuation after #3124

The original fixed-U signed keys (289,1) and (769,1) are excluded.
Six of the 74 original signed keys remain open.

| Key | v17(E) | Live bands | Through 97 | Through 223 | Stock groups |
|---|---:|---:|---:|---:|---:|
| (289,1) | 2 | 21 | 41,072 | 7,779 | 1 |
| (769,1) | 0 | 112 | 82,275 | 15,619 | 4 |

The two original live address totals are 17,809,913,133,001 and
35,697,025,716,076. All 23,398 scalar stock gcds were 1. Independent
modular products matched the complete stock result, including every
band and each group. Exact geometry, candidate digests and stock
ownership matched the separate count-only preflight band for band.
The measured scalar-plus-product run took 68.5 seconds.

## Signed geometry and real stock cover

Both keys retain e modulo 32 equal to 1 and e modulo 3^19 equal to
390121420, with their separate true denominators and height bounds.
The (289,1) denominator has depth two at 17 and allowed unit classes
1, 3, 5, 8, 9, 12, 14, 16. Its adverse depth-one transfer on u=2
would accept (9,2), while the actual depth-two read (10,1) rejects.
The (769,1) denominator is a unit at 17.

The existing gates through 223 fit the combined 30,000 cap.
Every band receipt retains its old allocated orientations and
actual cover. There are 12 and 320 already covered orientation
records within the live bands, respectively. Both keys have zero
fully inherited bands. The checker verifies the stock orders and
that the complete used stock product divides original N/E for
each denominator.

| Key | Cover blocks | Bands | Candidates | Product gcd |
|---|---|---:|---:|---:|
| (289,1) | 31 | 21 | 7,779 | 1 |
| (769,1) | 29,30 | 91 | 12,722 | 1 |
| (769,1) | 29,30,31,35 | 1 | 135 | 1 |
| (769,1) | 29,32 | 13 | 1,834 | 1 |
| (769,1) | 30,33 | 7 | 928 | 1 |

Replacing the actual block 31 with block 29 at (289,1), residue 1,
loses the original allocation (31). Deleting any one of 29, 30, 31
and 35 from the largest true cover at (769,1), residue 1, exposes
a corresponding real singleton allocation. The receipts record
the exact uncovered allocations and omitted stock hashes. A
nonunit scalar result enters the literal N/e divisibility check
and both original integer-square conditions when integral.

## Replay

Use the exact pinned
[#3124 package](https://github.com/Samsen879/a303656/tree/9cd9412d5d799cec6fc5c13763d3d837a3f1115e/analysis/d13_j9_post3117_mod223)
at `--prior-3124`. The previous package documents all earlier
arguments. Keep `--local` pointing at the #3117 directory with its
native census compiled from the pinned C++ source, then append
`--prior-3124` to that exact previous argument list.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_projections.py --inputs /path/to/native-inputs
python3 -B replay.py "$@" --prior-3124 /path/to/3124 --product-only --verify-dir .
```

The short verifier reads the sealed receipt with the true native
stocks and original dividend. It independently reconstructs both
signed projection digests, all allocation hits, exact signed
endpoints, original ownership and the five unit group folds.
The product-only command regenerates the receipt for byte
comparison. Omitting the mode option runs scalar verification
and compares fresh modular products. `--count-only` gives the
same signed candidate geometry without any stock tests.

One combined receipt preserves all 133 live band records. The
preflight is a local independent comparison and is outside the
portable manifest. The official result binds the ordered
eight-key input digest
`90aa08e7a11caad8445b48b5663e1309d59ca14fa022b2d20ad6547caddf0c6f`.

## Exact public receipt transport

The canonical 1,235,574-byte JSON is supplied in 4 flat ASCII chunks,
not as a nested archive. Restore it before the replay commands above:

```sh
sha256sum -c TRANSPORT-SHA256SUMS.txt
python3 -I -B unpack_receipt.py
sha256sum -c SHA256SUMS
```
