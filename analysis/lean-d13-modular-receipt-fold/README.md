# D13 modular receipt folds

`ModularFold.lean` proves that the tail-recursive reduced fold equals
the exact product reduced modulo the supplied modulus. The empty product
is represented by `1 % m`. Appending factor lists multiplies their residues
and reduces once. Any shared divisor greater than one, in particular a
shared prime, survives in the product of every factor list containing that
factor. Lean proves both the gcd obstruction and the absence of a modular
inverse.

`ReceiptContract.lean` associates each supplied factor with a clip ID,
plan ID, and half-open interval. `adjacent_compose` merges checked
chains with endpoints `[lo,mid)` and `[mid,hi)` and gives the exact
merged residue from the two verified residues. Such a merge certifies
interval geometry and multiplication for the two blocks. A whole-window
claim also uses the original manifest.

`checkWholeProduct` checks the ledger flag, a positive modulus, and equality
between the supplied residue and the recomputed modular product. The ledger
and modular fold operate on projections of the same receipt list.
`reportUnit` returns the canonical residue only when this check passes
and its gcd with the modulus is 1. `reportUnit_sound` gives the corresponding
ledger and exact-product facts, including gcd 1 for the unreduced product.
A missing original clip prevents any unit report, even when the sample
residue and gcd happen to agree with the complete computation. The positive
modulus includes modulus 1, using the gcd criterion for its only residue.

The two ledger files come unchanged from `D13-clip-ledger-lean.zip` with
SHA-256 `cbe16d041154a5e608cf78b231c8dd126785b4d99379f873f5ad3044ff057d84`.
The manifest, target endpoint, and per-clip factors are supplied inputs.
Their source authenticity and the connection between supplied factors
and native terminal records remain external. The controls use synthetic
receipts over modulus 35.

| Control | Verified result |
| --- | --- |
| Adjacent blocks | Residues 2 and 3 merge to 6 with full coverage |
| Omit factor 71 and its clip | Residue 6 and gcd 1, no report |
| Replace factor 71 with 14 | Complete exact product has residue 14 and gcd 7, no report |
| Add and reorder factors around 14 | No unit and no modular inverse |
| Supply a forged residue 11 | Gcd 1, no report |
| Modulus zero | No report |

## Cold replay

Run from the extracted directory with Lean 4.28.0 release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh
```

With the pinned Elan toolchain, use `sh replay.sh`. The script verifies the
source hashes, rebuilds every local module in a temporary directory, checks
38 theorem declarations for ordinary Lean axioms, and runs the executable
controls. The Lean proofs and controls use bundled Std.
