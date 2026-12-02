# Original D13 j=9 keys (633313,1) and (148417,1)

Both original signed keys are excluded. This leaves 41 open in
the original 74-key scope. The pair consists of the two smallest
open keys after #3044, ordered by exact signed progression size
and then by key. The tied (148417,17) window remains open.

| Key | Signed addresses | Through mod 29 | Through mod 53 | Through mod 43 | Nonunit stock gcds |
|---|---:|---:|---:|---:|---:|
| (633313,1) | 6,579,166,355 | 29,421 | 13,459 | 4,997 | 0 |
| (148417,1) | 6,605,667,231 | 29,158 | 13,153 | 4,867 | 0 |

The mod-43 check saves 16,748 stock tests. The receipt checks
all 9,864 retained candidates against mandatory block 31 and
records whole product gcd 1 for each signed key.

## Replay

Start from [the immutable #3044 source](https://github.com/Samsen879/a303656/blob/ccd6b651e4bad6a12ea0daae49f184a7801a2620/analysis/d13_j9_693617_279089_depth_one/README.md)
and use the same compact native input directory. The four prior
directories supply their pinned receipts and the pinned replay modules
for #3038, #3041, and #3044. None of their stock tests are rerun.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" | cmp receipt.json -
```

The product-only path obtains the same whole residue by sequential
modular multiplication. The scalar path computes separate exact
per-band integer products and then folds them modulo block 31.
A unit product gcd certifies every scalar gcd, and the product-only
path reconstructs and compares both scalar-stream hashes.

## Unit gate selection lemma

Let \(e=Eu\), \(E\mid N\), and suppose every prime factor of the
unknown residual product \(u\) is above the authenticated floor \(B_0\).
For a prime \(p<B_0\) with \(p\nmid E\), any genuine candidate has
\(p\nmid e\). Define the receiver table on nonzero \(x\bmod p\) by

\[ t=gN x^{-1}-13Hx,\qquad
R_-(x)=\sigma-t^2,\quad R_+(x)=\sigma+52A-t^2 \pmod p. \]

When \(N/e\) is integral these are the residues of the two literal
integer radicands. Both must be square residues, including zero.
One exact table on e therefore serves every admissible denominator.
A residue \(u\bmod p\) is allowed precisely when \(Eu\bmod p\)
belongs to this table. The verifier also computes both radicands
after multiplication by the unit square \(x^2\). This gives an
independent check without inversion.

To decide whether a new prime is worth using, count the actual
previously retained sparse indices by residue modulo p. Sum only
the counts for allowed translated classes. This gives the exact
post-gate size before any stock tests, without relying on uniform
distribution. The code checks that p is new for the inherited gates,
below the residual floor, and coprime to the band stride.

The authenticated floor is 296,728,550,909. The replay checks both
literal denominators divide N, both are units at 43, and the
receiver gives gN=24, 13H=1, sigma=42 and sigma+52A=29 modulo 43.
The table has 16 accepted classes of 42. The two keys also have
depth zero at 17. An original depth-one control from #3044 still
reads (9,2) after dividing the upper radicand by 17 squared and
rejects invocation of the unit formula. That control is arithmetic
only. It is outside the new stock batch.

## Adverse transfer and stock coverage

At the in-height (148417,1) address u=922479390343951907914753,
the correct e class modulo 43 is 6 and the radicands are (38,25).
The unadjusted table for (633313,1) would read e class 13 and
produce (27,14), rejecting this genuine projected address. Its
literal N/e remainder is nonzero, so it is a gate control only.

The checker authenticates signed heights, roots, order-labeled
bands and inherited covers. Opposite CRT traversals and an
independent exact join count agree, with short direct-coordinate
controls and exact translated histograms on all 21 retained bands.
The receiver reconstruction verifies both original seven-row anchors,
oriented norms, heads, exact valuations and all 42 inert conditions.

Every surviving allocation of both keys contains block 31. This
remains necessary for the (31,31) allocation of (633313,1), where
the two primes could coincide. The proof uses only the mandatory
unit gcd exclusion in that case. It does not assume a repeated
prime's square divides a stock known to contain the prime. A
nonunit triggers literal N/e and both integer square tests, and
a compatible survivor remains explicitly unresolved.
