# Source pins and offline replay

- [#3034, one-prime survivor, exact head c700edb53518c0878a865a13f8664a6e3f2a58a5](https://github.com/Samsen879/a303656/commit/c700edb53518c0878a865a13f8664a6e3f2a58a5). The published proof SHA-256 is 093b7deca1f5aecf6cbcfa79f58f2fe5c07d54c4234c6dd3c29fc173d898d7c1.
- [#3032, signed extraction, exact head a963c7a587165003ef1a90d2931259d1d5b2578d](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d).
- [#3029, original balanced bulk incidence and adverse far marks, exact head a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8).
- [#3015, original dyadic endpoint kernel](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8), [#2353, literal endpoint multiplier](https://github.com/Samsen879/a303656/pull/2353), and [#2276, Brun signs and split-prime product](https://github.com/Samsen879/a303656/pull/2276).
- [Nair–Tenenbaum, Short sums of certain arithmetic functions](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7), Corollary 3 and its dependence through Theorem 1.
- [Weil–Estermann for arbitrary moduli](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12663), Section 3.5.

Run the standard-library checker with python3 -I -B replay.py. It uses integer and rational arithmetic to check the near progression hypotheses, true signed harmonic and endpoint convention, both determinant pivot formulas, and adverse far configurations. The uniform analytic estimates are proved in PROOF.md.
