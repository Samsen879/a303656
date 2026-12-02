# Source pins and exact replay

- [#3039, joint determinant count, exact head ac0d2d706367cb8e181bb64ebb42244d54df0749](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749). The pinned proof SHA-256 is ced24bb051fd304806eeef40e9ba25eb1c63c6e80249a427a88171ebf791c280.
- [#3034, one-prime survivor and row weight, exact head c700edb53518c0878a865a13f8664a6e3f2a58a5](https://github.com/Samsen879/a303656/commit/c700edb53518c0878a865a13f8664a6e3f2a58a5).
- [#3032, signed Brun polynomial and full removal, exact head a963c7a587165003ef1a90d2931259d1d5b2578d](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d).
- [#3029, original balanced bulk incidence and projection formula](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) and [#3015, dyadic endpoint kernel including clipping](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8).
- [#2353, literal endpoint multiplier](https://github.com/Samsen879/a303656/pull/2353) and [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).

Run python3 -I -B replay.py from this folder. The standard-library replay checks exact rational endpoint and harmonic comparisons, the native marked rows in two lower bands, all original prime assignments and Möbius projections, and clipped dyadic sums. The analytic estimates and applicability are proved in PROOF.md.
