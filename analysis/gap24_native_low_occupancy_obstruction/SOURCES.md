# Source pins and exact replay

- [#3086, growing-rank occupied-bin family, exact head e661239db26fc8a3a5e6b96075d8c6e706d55027](https://github.com/Samsen879/a303656/commit/e661239db26fc8a3a5e6b96075d8c6e706d55027). The pinned proof SHA-256 is 96bc1705e250840c2c23c25e149830fec00a583baf29fe30b1453f988083e51e.
- [#2276, original Brun bins and correction, Section 4](https://raw.githubusercontent.com/Samsen879/a303656/refs/heads/research/web4-o4-gap24-boolean-two-thirds/analysis/web4-o4-gap24-boolean-two-thirds/O4_round4_proof.md) and [#3032, signed extraction and bin product bounds](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d).
- [#3076, physical full-spectrum localization and exact projected zero](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a) and [#2353, actual smoothed endpoint kernels and physical cuts](https://github.com/Samsen879/a303656/pull/2353/files).

Run python3 -I -B replay.py. At v=65536 the native fixtures have two fully empty later bins and anchor dyad [300,600). The checker uses integer and rational polynomial evaluation in the original bins. It sums the hit and miss anchors separately for both eligible occupancies, checks the exact centered complete-period sum on a marked triple, and checks both original physical equality cuts. PROOF.md gives the asymptotic row control and its scope.
