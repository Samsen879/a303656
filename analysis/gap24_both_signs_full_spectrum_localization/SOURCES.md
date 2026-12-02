# Source pins and exact offline replay

- [#3071, reciprocal-mass envelope, exact head 4e0f7d6ceb5ba49deac66dca6392199f9cbab2d1](https://github.com/Samsen879/a303656/commit/4e0f7d6ceb5ba49deac66dca6392199f9cbab2d1). Its proof SHA-256 is 1a024e9d4303d2ce9a16d69b168ea5add6dc08d3607066f26be7eee3f034fc3e.
- [#2353, exact endpoint kernel, compact support, and original physical cuts](https://github.com/Samsen879/a303656/pull/2353/files).
- [#3029, original signed projections and CRT lift factors](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) and [#3032, the signed optional polynomial](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d).
- [#3039, fixed-resultant near representation bound](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) and [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).

Run python3 -I -B replay.py. It uses only integer and rational arithmetic. A finite native fixture uses rational endpoint scales to evaluate the literal box-spline Fourier profile exactly and compare the complete finite signed endpoint spectrum with its four projections in a cyclic group algebra. It checks separate cancellation of the two endpoint means, both physical equality atoms, and the physical displacement comparison. PROOF.md gives the uniform critical-width estimates.
