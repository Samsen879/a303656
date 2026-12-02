# Signed Hensel affine cycles

This is a flat Lean 4.28.0 Std development. The proof uses Euclidean integer remainders. Positive moduli give canonical residues.

## Reusable theorems

For positive depth `e`, Lean proves `p^(e+1) ∣ (p^e)^2`. For every signed integer `j` it then verifies
`(1 + p^e*d)^j ≡ 1 + j*p^e*d mod p^(e+1)`.
Negative exponents use `1 - p^e*d`, whose product with the forward base is proved congruent to one. The underlying proof accepts any coefficient with square zero modulo the chosen modulus.

The quadratic integer pair multiplication has the same signed affine form, with a checked inverse on both sides. The observable `W(z) = 100*z^4 + 36*z^2 + 5` preserves this affine form to first order. Given the exact reduced orbit relation, the values at steps zero and one determine the full divided slope. If those two values are congruent to `h*A` and `h*B` modulo `p*h` with `h ≠ 0`, each signed step has observable residue `h*(A + j*(B-A))`. This formalizes the two-sample method in the [pinned #3087 source](https://github.com/Samsen879/a303656/blob/49b636f4ecf29a4345a6c44a9f54ee54a5df1482/analysis/h91_literal_finite_parity/replay.py).

For positive `p` and an explicit inverse `i` of the slope modulo `p`, the only lift class is `j ≡ -A*i mod p`. Lean gives the unique canonical digit and transfers it through a positive parent period `T` to a class `x ≡ r mod T*p`. On the signed inclusive interval `[L,U]`, that class is empty exactly if
`floor((U-r)/(T*p)) < ceil((L-r)/(T*p))`.
A nonzero reduced coefficient also certifies divisibility by `h` and excludes divisibility by `p*h`.

## Pinned 823 controls

The [#3089 source](https://github.com/Samsen879/a303656/blob/3d7853489a2eca4ddbd705894323ea560426ac4f/analysis/h91_literal_boundary_parity_shifts/replay.py) gives reversal address `324334167`, parent address `42 mod 103`, and observable residue `434*823 mod 823^2`. Lean checks the exact divided samples, inverse, and geometry. The unique lift digit is 790 while the reversal index is 77 modulo 823. Under the reduced orbit premise this gives exact depth one.

For the archived depth-three address `-338825050`, the parent progression is `9999385 + 69764887*j` and the address uses `j = -5`. Lean checks the corresponding literal pair against the signed model and proves the depth-four child is `777413142 mod 57416502001`. The padded interval `[-342904757,343015868]` has lower and upper progression indices 0 and -1, so this child has an empty intersection. The same model certifies exact depth three at the archived address.

The interface `OrbitMatches` keeps the correspondence with raw Pell values explicit. The Lean proof covers the congruences and these two finite controls. The complete panel, other rows at the reversal, and whole-window parity totals are outside the proof. Closed synthetic controls show why positive depth and a unit slope matter and exercise a signed endpoint exactly on a lift.

## Replay

From this source directory, use the included Elan marker or set `LEAN` to a Lean 4.28.0 release binary.

```sh
bash replay.sh
```

The script checks hashes, compiles from flat source in a fresh directory and audits 32 named declarations. Closed controls use kernel reduction.

For byte-exact native regeneration, provide the two pinned `replay.py` files from #3087 and #3089 and the original `verify.py` and `base_plane_verify.py` from the [frozen #1434 source](https://github.com/Samsen879/a303656/tree/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density). The extractor authenticates the four files, reads the two selected controls, and evaluates only the targeted orbit and lift arithmetic.

```sh
set -o pipefail
python3 -IB extract823.py SOURCE_3087_DIR SOURCE_3089_DIR SOURCE_1434_DIR | cmp Native823Data.lean -
```
