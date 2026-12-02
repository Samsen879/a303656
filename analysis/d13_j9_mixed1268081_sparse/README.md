# Exact sparse closure of fixed-U D13 j=9 (1268081,17)

This delta generalizes the product-coordinate construction in
[#3027 at 77c7a00](https://github.com/Samsen879/a303656/commit/77c7a00e8d28a0690f9e5175dfe4c0d9ab576176).
The original scope map is
[#3021 at afce3509](https://github.com/Samsen879/a303656/commit/afce35094cbf8d84491ebf1eda56d9ed6b516f84).
Only the original ((1268081,17)) key is newly excluded.

The replay maps 53 still-open pinned keys before this increment.
Of these, 41 have block 31 in every surviving allocation, three
have block 30 in every allocation, and one has block 33 in every
allocation. The other eight need multiple blocks for a unit-gcd
hitting test. Each row records all surviving allocations, an exact
stock hitting set, and its signed AP band lengths. It also records
whether the additional gate moduli are units and the bands fit
one CRT wheel period.

The shortlist consists of the three keys with at most four bands
and at most one billion projected addresses. The count-only
sparse join gives exact counts through nine additional gates.

| Key | Live original AP addresses | Nine-gate count | This certificate |
|---|---:|---:|---|
| (1268081,17) | 773,131,460 | 12,585 | 9,948 after 7 and 13, then complete stock exclusion |
| (1260097,1) | 778,030,035 | 12,507 | Count only |
| (1260097,17) | 778,030,035 | 12,653 | Count only |

For the selected key, all 9,948 products have unit gcd with both
block 31 and block 33. Every product also has nonzero remainder
against their exact stock product. The old signed projection
excludes all other allocations for this key.

The true nonunit mod-17 gate is rebuilt at (v_{17}(e)=1).
The public unit mod-17 gate would erroneously discard these
bands. The stored controls include a genuine in-height signed
point that passes all necessary gates, fails stock divisibility,
and gives a nonzero original (N/e) remainder. The other
controls reject an original-height point at the nonunit mod-17
gate and a surviving-band point at the additional unit gates.

## Replay

Collect the public inputs using [INPUTS.md](INPUTS.md). Python
3.11+ with its standard library is sufficient.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/public-inputs | cmp receipt.json -
```

See [PROOF.md](PROOF.md) for the allocation, wheel translation,
fixed 15,000-address scalar cap, and original quotient and
square obligations. The two count-only keys have no new stock
verdict in this package. No progression product or large scan
is needed.
