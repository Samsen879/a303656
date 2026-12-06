# Original D13 j=9 keys (693617,1) and (279089,17)

Both original signed keys are excluded. Every one of the 20,441
retained addresses has gcd 1 with block 31. A separate exact
per-band product fold also has gcd 1 for each key. The other 43
open keys in the original 74-key ledger are outside this result.

| Key | Signed addresses | Inherited gates | Also mod 29 | Also mod 53 | Nonunit stock gcds |
|---|---:|---:|---:|---:|---:|
| (693617,1) | 4,947,076,841 | 63,644 | 21,989 | 9,905 | 0 |
| (279089,17) | 5,269,250,921 | 67,568 | 23,103 | 10,536 | 0 |

The first key's 14 bands, exact counts, index digests and direct
controls match its prepared count-only receipt in #3041. The other
key is the next-smallest open key by exact signed progression size.
It has six retained bands. Four other bands inherit complete unit
covers from the earlier signed transfer proof. Total stock tests
were 20,441 against the cap of 30,000.

## Inputs and commands

Use the public input paths named in [#3041](https://github.com/Samsen879/a303656/blob/26fec61841e5412bdab24be36d6081d514874401/analysis/d13_j9_1155169_74593_sparse/README.md).
The three prior directories supply their respective `receipt.json`
and, for #3038 and #3041, `replay.py`. The replay authenticates each
used source and receipt before importing the individual helpers. It
rebuilt the 45-key open ledger without running the earlier stock
certificates.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041
python3 -B replay.py "$@" --count-only
python3 -B verify_product.py "$@"
python3 -B replay.py "$@" | cmp receipt.json -
```

`verify_product.py` independently computes incremental modular
products and reconstructs the entire scalar receipt stream from
their certified unit gcd. It executes no per-address stock gcd.
The final command is the full scalar reproduction.

## Mathematical scope

The checker reconstructs the original \(N\) and both original
seven-row anchors. It checks both oriented Gaussian norms, both heads,
ordinary height, 49 exact valuations and 42 inert conditions per
anchor. The receiver is tag 1694572635. Each physical sign retains
its original height endpoints, signed root, order-labeled bands
and inherited gates.

For \(e=Eu=17w\), both keys have \(v_{17}(e)=1\) and
\(v_{17}(N)=2\). Write \(T=g(N/e)-13He\). Its residue is
a multiple of 17, and the lower radicand is 9 modulo 17.
The upper radicand has \(17^2\) as a divisor. Reading its
quotient modulo 17 requires \(T\) modulo \(17^3\). The checker
compares the normalized trace at that modulus to the depth-one
formula. Both original radicands, at the unit primes 29 and 53,
give the new necessary gates. The checker verifies them through the
unit inverse, the denominator-cleared formula and the normalized
trace. It admits zero square residues where applicable. Actual u
is a unit at these primes because each residual prime is above
the authenticated floor. Opposite CRT traversal and a separate sparse
count agree across all bands. Short direct-coordinate controls check
both added gates in each band.

The actual unordered allocations for (693617,1) are (29,31)
and (31,32). The sole allocation for (279089,17) is (31,33).
Every one requires a block-31 prime factor. The checker verifies
coprime stocks and exact divisibility of their union by N/E.
A unit gcd with block 31 excludes every allocation simultaneously.
The stock loop records all nonunits and, for an exact full-stock
hit, divides the literal original N by e and checks both integer
radicands as squares. No address reached that step in this result.
