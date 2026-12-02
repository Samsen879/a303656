# Original D13 j=9 keys (148417,17) and (111361,17)

Both original signed keys are excluded. This leaves 39 open keys
in the original 74-key scope. The two tested keys are the first two
by exact signed progression size in the pinned 41-key open ledger.

| Key | Signed addresses | Through mod 29 | Through mod 53 | Through mod 43 | Nonunit stock gcds |
|---|---:|---:|---:|---:|---:|
| (148417,17) | 6,605,667,231 | 29,167 | 13,223 | 4,897 | 0 |
| (111361,17) | 8,803,740,209 | 39,283 | 17,751 | 6,672 | 0 |

The denominator-translated mod-43 table takes the combined count
from 30,974 to 11,569, below the 30,000 cap. Every retained
candidate has unit gcd with block 31. Both exact product folds
also have gcd 1. Each key has four retained bands and four bands
covered by authenticated prior unit certificates.

## Replay

Use the compact public input directory and predecessor paths in
[the immutable #3048 source](https://github.com/Samsen879/a303656/blob/2464998aead03bf2b920cac90b03c771af8e0e91/analysis/d13_j9_unit_gate_prime43/README.md).
The `--prior-*` arguments take directories for the named
receipts and, as applicable, replay modules. Used input bytes
are SHA-256 checked and prior stock scans are not repeated.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" | cmp receipt.json -
```

The product-only path multiplies incrementally modulo each stock
product. The scalar path independently computes the exact integer
products by band and then folds them. A unit product gcd proves
the scalar values are all 1, so the product-only path reconstructs
both scalar stream hashes with no per-address gcds.

## Reusable allocation cover

In a band, let \(\mathcal E\) be its full set of allowed block
allocations. A cover is a set H of blocks intersecting every
allocation. If \(M_b\) is the authenticated stock of block \(b\),
a genuine product \(u\) has \(\gcd(u,\prod_{b\in H}M_b)>1\).
One prime from the intersecting block suffices, even when an
allocation repeats a block. For a band or a group of bands with
the same cover, a unit gcd of the candidate product with that
stock product excludes every candidate there. Every band must be
covered for a whole-key conclusion. A nonunit requires the scalar
branch, which retains the address, tests literal N/e and the two
integer squares when the division is exact, and leaves any
remaining hit open. The proof requires only stock support at this
stage, even if a repeated prime needs a separate multiplicity check.

The cover chooser enumerates subsets of the six authenticated
stocks, minimizes the sum of stock bit lengths, and records a
witness block for each allocation. It also records the uncovered
allocations after deleting any chosen block. Both tested keys have
only allocation (31,33). Block 31 is the lighter valid cover. The
checker verifies their stock union divides the exact original N/E.

The first still-open key with no common block is (693617,17).
On that genuine metadata-only control, the minimum overall cover
is {29,32}. Deleting 29 leaves the singleton (29) uncovered.
Deleting 32 leaves (31,32) and (32,35) among the uncovered
allocations. Using the actual order allocations per band, the
cover divides into the following disjoint groups.

| Cover | Retained bands | Signed progression addresses before square gates |
|---|---:|---:|
| {29} | 70 | 24,735,384,204 |
| {29,32} | 14 | 4,947,076,841 |

The control has 56 other bands covered by earlier certificates.
These are pre-gate address counts. This control received zero
candidate stock tests and remains open.

## Original receiver and gates

The checker reconstructs both original seven-row anchors, their
two oriented norms, heads, exact valuations and 42 inert checks.
It authenticates the original height, signed roots, exact order
allocations, N and the residual prime floor. The same mod-43
e-table is translated separately for each actual divisor E of N.
Both tested E are units at 17 and 43. The control has depth one
at 17. Its trace is evaluated at 17 cubed and the upper radicand
read after division by 17 squared. The checker evaluates the
actual depth-one gate on every one of its retained bands.

Each tested band compares opposite sparse CRT joins, the separate
exact join count, a short direct-coordinate control, and the exact
translated mod-43 histogram. No full progression is scanned.
