# Source pins and replay

- [Original Brun weights and Boolean scope, #2276](https://github.com/Samsen879/a303656/pull/2276). Staged O4_round4_proof.md SHA-256 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775.
- [Exact phase chart, endpoint multiplier and smoothing estimate, #2353](https://github.com/Samsen879/a303656/pull/2353). Staged README.md SHA-256 d105349bff68e429921e9b80c168f30294d365436fcd8c2bd898b59c3f032c2a.
- Exact shared-frequency divisor contraction from the prior local proof. SHA-256 a5c1d6a6f5476b708d09abbe529c4d63ca75ed576d87215821b16d02638ac62d. Its integer-frequency case is rederived here.
- [Arbitrary-modulus Kloosterman estimate, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291). The arbitrary real twist completion and the window errors are proved in PROOF.md.

Run the offline standard-library controls with python3 -I -B replay.py. These checks verify exact algebraic formulas on fixed examples. The uniform pointwise bound is the analytical theorem in PROOF.md.
