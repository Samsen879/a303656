# Source pins and exact replay

- [Signed two-variable coefficient bound, exact #3032 head a963c7a587165003ef1a90d2931259d1d5b2578d](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d). Local PROOF.md and replay.py matched public SHA-256 ad484f87eadf187c6be4c0770c361923c093a0e4f780677e76fb4d5ead008dbb and 5be528b4e6a942b13760b00199e3e48471aba0dca6eb401be7a3a5b92962a9b7.
- [Original dense bulk incidence target, exact #3029 head](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8).
- [M. Nair and G. Tenenbaum, Short sums of certain arithmetic functions](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7), Corollary 3 and the coefficient/discriminant dependence in Theorem 1. The progressing polynomial \(u(pu\pm24)\) has fixed discriminant \(24^2\).
- [Original Brun bins and split-prime product, #2276](https://github.com/Samsen879/a303656/pull/2276), [literal endpoints and smoothing, #2353](https://github.com/Samsen879/a303656/pull/2353), and [native annulus and geometric kernel, #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8).

Run python3 -I -B replay.py offline. The checks retain p=13 and remove q=17 in both phase examples. They check the two literal progressions, omitted-prime lift normalization and signs, exact exceptional-weight expansion, and half-open endpoint controls. The analytic estimate only concerns the one-prime surviving projection.
