# Original D13 j=9 key (693617,17)

The entire original signed key (693617,17) is excluded. This
leaves 38 open keys in the original 74-key scope. No other key
was tested.

| Cover | Live bands | Signed addresses before gates | Through mod 53 | Through mod 43 | Nonunit stock gcds |
|---|---:|---:|---:|---:|---:|
| {29} | 70 | 24,735,384,204 | 49,440 | 18,569 | 0 |
| {29,32} | 14 | 4,947,076,841 | 9,864 | 3,667 | 0 |

The exact count after the existing mod-43 gate is 22,236,
within the 30,000 cap. No new prime was used. The other 56
nonempty bands contain 19,788,307,363 signed addresses and
are excluded by inherited unit covers. The 140 band residue
classes are disjoint. Their total before the inherited covers
is 49,470,768,408 signed addresses.

## Inputs and replay

Use the compact native input directory and previous dependencies
from [the exact #3052 source](https://github.com/Samsen879/a303656/blob/af06b8274c8bc7d84f48cabd62e31c755360f34d/analysis/d13_j9_band_stock_cover/README.md).
The prior directories supply pinned receipts and required replay
modules. The verifier authenticates those bytes and calls their
geometry and receiver helpers. It runs no previous stock tests.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" | cmp receipt.json -
```

## Coverage and exact tests

The replay independently reconstructs all 84 live cover records
from their order labels and compares them with #3052. It also
reconstructs the 56 completely covered bands by authenticating
the earlier block-30, block-31 and block-33 products and checking
the exact subset inequalities for those covers. Each live band
uses the full surviving allocation set. The choice of blocks
intersects every one of its allocations, as recorded in the receipt.

If \(M_H=\prod_{b\in H}M_b\) is the product of the stocks in
that band’s cover \(H\), any genuine residual \(u\) has a prime
factor in common with \(M_H\). The scalar tests all have unit gcd
with their own cover modulus. The scalar path also forms exact
integer products by band. The product-only path instead uses
incremental modular multiplication for every band. The per-band
and group product residues and their gcds agree, and the
product-only path reconstructs all scalar stream hashes from
the unit gcds. Any nonunit in scalar mode triggers the original
literal N/e test and, if integral, both integer square tests.

The verifier rebuilds the actual receiver and both original
seven-row anchors, with both oriented norms, both heads, ordinary
height, 49 exact valuations and 42 inert checks per anchor.
The original denominator E divides N and the authenticated
stocks for every surviving allocation divide N/E. The residual
prime floor validates the unit gates at 29, 53 and 43. The mod-43
table is translated by the actual E.

Here \(v_{17}(E)=1\) and \(v_{17}(N)=2\). The two literal
radicands are evaluated with the original normalized trace at
17 cubed. The lower residue is 9 modulo 17. The upper read uses
division by 17 squared before taking its residue modulo 17.
The replay checks the resulting depth-one table against the
independent normalized formula and tests all band classes.

All 84 live bands use opposite sparse CRT traversals and a
separate exact count, with direct native-coordinate controls at
the initial and final blocks and around the first retained hit.
There is one positive and one negative mod-43 control in each
cover group, all at actual signed in-height addresses. Each
positive control has nonzero N/e remainder.
