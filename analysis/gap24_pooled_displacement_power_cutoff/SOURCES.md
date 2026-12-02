# Source pins and exact replay

- [#3054, norm-resolved determinant incidence, exact head 8afff655f5a3aa97f33b0d493dc263dbdce3ddbe](https://github.com/Samsen879/a303656/commit/8afff655f5a3aa97f33b0d493dc263dbdce3ddbe). The proof SHA-256 is c75dff11cf4dba69397f0037b18a413f94da6814fab3a9f01e36652467057f4d.
- [#3039, fixed-resultant short interval and marked completion](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) and [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).
- [#3047, original signed plateau argument](https://github.com/Samsen879/a303656/commit/801ef197eb21b2bdd0f68b0dd72a46dbe55dfe4e), [#3029, projected numerator normalization](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8), and [#2353, literal profiles and endpoint convention](https://github.com/Samsen879/a303656/pull/2353).

Run python3 -I -B replay.py. The finite-sum check uses exact fourth roots of unity, while the native fixture uses rational bounds on logarithms and radii. Each phase has two marks with separated row scales in the same literal physical shell and genuine harmonics at the power cutoff. The replay also verifies a true crossing and both equality cuts. PROOF.md gives the uniform argument.
