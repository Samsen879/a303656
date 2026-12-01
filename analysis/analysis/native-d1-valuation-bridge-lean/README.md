# Checked valuation bridge for the native seven-row certificate

Lean 4.28.0 now checks the bridge from a finite multiplicative relation to the seven independent exponents. For the actual A303656 offsets \(K_j=U^2-3^{E_j}>0\), `SevenRows.Native.native_exponents` proves
\[
\prod_j K_j^{\max(z_j,0)}=\prod_j K_j^{\max(-z_j,0)}
\quad\Longrightarrow\quad
z_j=0\ \text{for all }j.
\]
Its inputs are positivity, the seven residues of \(U\), and the standard valuation laws on positive integers. The reusable theorem `SevenRows.signed_exponents` only requires additive observations with the certified incidence matrix. It applies each observation to both products, subtracts the resulting sums, and invokes the checked rational kernel.

**Verification boundary.** Lean checks that the modular reads give exact valuation labels 0 or 1 under the divisibility laws, and checks all 49 labels from the recorded residues. Python independently reconstructs the full \(U\), checks positivity and primality, and verifies those residues and valuations. The full integer reconstruction and construction of prime valuations remain outside Lean. The axiom audit reports `propext`, `Classical.choice`, and `Quot.sound` for the bridge and only `propext` for the 49-entry check. There is no `sorryAx` or `native_decide` dependency.

A fresh extraction passed the full replay. As a negative control, the script replaces \(5301533\) by \(5302369\) **and uses the actual residue of the same \(U\)** at the replacement prime. Lean rejects the mutated table. Python independently reports `0000000` where the certificate requires `1101001`. No GitHub writes were made.


Run `sh replay.sh` with Lean 4.28.0 on PATH. The root separately verified the pinned archive SHA-256 and reran the independent Python check; the staged Sol runner verified Lean. Follow-up to #2239 and #2208; not a proof of the pointwise conjecture.
