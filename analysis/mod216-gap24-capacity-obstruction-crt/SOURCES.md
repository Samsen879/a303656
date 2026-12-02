# Source pins

The proof and replay in this directory are standalone for the new obstruction and exact contraction. The comparison to the previous analytic estimates uses the following read-only source copies. No network is used by the replay.

| Use | Public reference | SHA-256 of staged text |
|---|---|---|
| Original fixed phases, Boolean quantifier, Brun coefficients | [PR #2276](https://github.com/Samsen879/a303656/pull/2276) | O4_round4_proof.md 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775 |
| Original disk endpoints, widths and signed smoothing error | [PR #2353](https://github.com/Samsen879/a303656/pull/2353) | README.md d105349bff68e429921e9b80c168f30294d365436fcd8c2bd898b59c3f032c2a |
| Prior single-row phase-difference control for context | [PR #2346](https://github.com/Samsen879/a303656/pull/2346) | README.md 628e6eb2e71d4651d1af10ffbcc20faca448f3a53bc68bcf094cbd8eec0c4044 |

The staged #2353 verifier has SHA-256 ab701b672f736b55bdc7f1a2790fcbed26e4217e2b3b0e54bc43f305a041aacd. The class-8 positive marked source/target proof used to identify the transfer boundary was a separate local artifact with SHA-256 8ac2270bfcabe9b758cd228c259e08c8595f4a76b65963fd37758e5ecab649f8.

Run the new replay with python3 -I -B replay.py. It tests the arithmetic and endpoints. The uniform primitive-row count and the adverse-part lower bound are proved in PROOF.md.
