# Exact block-31 pair exclusion at D13 j=9, (633313,17)

The target is the two-prime allocation (31,31) for the original
fixed-U receiver 1694572635. It starts from
[#3021 at afce3509](https://github.com/Samsen879/a303656/commit/afce35094cbf8d84491ebf1eda56d9ed6b516f84).
Every valid pair would give a quotient-coordinate product in the
5,042-element sparse gate cover. Every one of these products has
gcd 1 with the exact block-31 stock and a nonzero division remainder.
The pair is excluded. Together with the separate singleton exclusion
in [#3024 at f7374a6](https://github.com/Samsen879/a303656/commit/f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5),
this excludes the original ((633313,17)) key at (j=9).
Other keys and the general D13 problem are outside the certificate.

The full test uses 134,166 small CRT constructions, at most
126,528 rows across the two reusable wheels, and 5,042 scalar
gcds plus 5,042 scalar division remainders. It does not scan the
7,447,280 smaller-factor addresses or form a progression product.
The source uses the byte-pinned CRT and input functions from #3024
and verifies the stock tests again on the pair's product cover.

## Replay

Place the pinned public files in [INPUTS.md](INPUTS.md) in a flat
directory. Python 3 with its standard library suffices.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/public-inputs | cmp receipt.json -
```

The proof in [PROOF.md](PROOF.md) gives the four-class geometry,
cofactor inversion and the link to the original (N/e) and exact
square tests. The 2,048 scalar endpoint probes are separately
labelled controls. The complete exclusion comes from the full
sparse product-coordinate cover and stock tests.
