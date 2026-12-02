# Source pins and offline replay

- [Original signed Brun coefficients and Boolean target, #2276](https://github.com/Samsen879/a303656/pull/2276). Staged O4_round4_proof.md SHA-256 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775.
- [Original determinant chart and endpoint multiplier, #2353](https://github.com/Samsen879/a303656/pull/2353). Staged README.md SHA-256 d105349bff68e429921e9b80c168f30294d365436fcd8c2bd898b59c3f032c2a.
- [Weil–Estermann bound for arbitrary modulus, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291).
- The earlier local integer-mode proof established the endpoint-variation estimate, rederived here with constants uniform for the new family. Its PROOF.md SHA-256 is f8011c4c37c57ce3e9be69bf2874e2b0cf57202340b2680341af678018f4b5bb.

Run python3 -I -B replay.py offline with Python 3.10 or newer. It verifies the congruences, the extra marked digit when the prime divides the pivot, the exact complex phase arguments, and the literal examples of endpoint inclusion and exclusion. The uniform bound is proved analytically in PROOF.md.
