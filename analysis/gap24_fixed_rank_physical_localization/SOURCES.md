# Source pins and exact offline replay

- [#3076, rank-two physical localization, exact head d124b1bc12e8955c6e9c625a02f187e5cd63c29a](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a). Its proof SHA-256 is bc6238147cc589568e781b1c7fd2804163c1283027cde2e95ed8a838aaca3c8e.
- [#2276, original Brun construction, Section 4](https://raw.githubusercontent.com/Samsen879/a303656/refs/heads/research/web4-o4-gap24-boolean-two-thirds/analysis/web4-o4-gap24-boolean-two-thirds/O4_round4_proof.md) and [#3032, two-variable signed extraction](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d).
- [#3029, original projected support and signs](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) and [#2353, literal endpoint kernel and physical cuts](https://github.com/Samsen879/a303656/pull/2353/files).
- [#3039, divided forms of fixed resultant](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) and [Nair–Tenenbaum, Theorem 1 and Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).

Run python3 -I -B replay.py. The checker uses integer and rational arithmetic in the actual dyadic Brun bins at v=337. It compares finite differences of the original polynomial with marked-bin extraction, checks literal cap and over-cap coefficients, and verifies the native surviving forms and eight signed projections at both phases and physical cuts. PROOF.md contains the analytic argument.
