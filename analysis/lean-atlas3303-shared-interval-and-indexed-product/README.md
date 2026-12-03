# Independent #3303 interval validation

The input is the published atlas receipt at head
`3dc1eda803308c2e87b03056d1d9be390afb9d21`, SHA-256
`5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99`.
The extractor reads only class 62017 for the three named keys. Their
main after-components all start at 1177869763969 and have the following
inclusive upper endpoints.

| Key | Last address of the main component |
| --- | ---: |
| (1649,17) | 106013275603297 |
| (55969,1) | 8421006313249 |
| (74593,17) | 1369261248577 |

On period 279072 the common component has 685815 addresses. The second
component of (55969,1) remains separate and contributes nothing to the
intersection. Lean checks the exact membership equivalence, counts
before and after, adjacency to the recorded earlier unit interval, and
that shortening the common interval by one step removes exactly its
last address. The counts reduce to signed divide and remainder, without
listing the addresses.

For the limiting key, use its original physical product interval and
test the first excluded class-62017 address 1369261527649 as the fixed
factor. With a same-class partner, the weak forward order leaves just
the diagonal and the strict forward order is empty. The diagonal also
has original tag 1 modulo 32 in this control, whereas the key has tag
17. This is a local order and sign check with the original physical
scalars. The atlas does not publish the individual typed orientation
records, so their native classification and square gates remain source
premises.

The global scalars come from the receipt already pinned by #3303.
Their containing bytes have SHA-256
`04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b`.
To check them against that immutable receipt offline, run the extractor
with `--source-scalars /path/to/receipt.json`. Only the global envelope,
floor and denominator are accessed.

IndexedProduct proves that clipping a certified unit parent to disjoint
sets of indices preserves the unit result and excludes any attached
factor sharing a divisor greater than one with the modulus. Indices
carry multiplicity. Distinct addresses may have the same factor value.
The parent unit product is a hypothesis. The replay evaluates no stock
products and makes no original candidate exclusion claim.

[Exact atlas input](https://github.com/Samsen879/a303656/blob/3dc1eda803308c2e87b03056d1d9be390afb9d21/analysis/d13-j1-owner31-projection-atlas/d13-j1-owner31-projection-atlas-receipt.json) · [Common scalar source](https://github.com/Samsen879/a303656/blob/40a449374cda7627e899ea4259c0c81f906e428b/analysis/d13-qp3-lower-phase-factor-transfer/receipt.json)

## Replay

Use Python 3.9+ and Lean 4.28.0 Std from this flat directory.

~~~sh
bash replay.sh
~~~

An optional first argument selects the Lean executable. The script checks
the source hashes, regenerates the Lean metadata byte-for-byte, and builds
all modules into a temporary directory.
