# Source pins and offline replay

- [Squarefree antecedent, #2995](https://github.com/Samsen879/a303656/pull/2995), [exact head 662d5ef29cc97e7508f94fc05f5f4d2734faf74a](https://github.com/Samsen879/a303656/commit/662d5ef29cc97e7508f94fc05f5f4d2734faf74a). The local antecedent PROOF.md and replay.py match the public manifest, with SHA-256 87c41f9f5ef0e8611a46dc84d09ff1f529984b7da45557e25a4872fe48d7c7a8 and 50c6d999c3ad839bdcd25db4d8c41ceeb341a16efcd385feeeaae75f8088dd8a.
- [Original Brun coefficients, #2276](https://github.com/Samsen879/a303656/pull/2276). Local O4_round4_proof.md SHA-256 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775.
- [Literal endpoint geometry and multiplier, #2353](https://github.com/Samsen879/a303656/pull/2353). Local README.md SHA-256 d105349bff68e429921e9b80c168f30294d365436fcd8c2bd898b59c3f032c2a.
- [Weil–Estermann bound for composite moduli, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291).

Run python3 -I -B replay.py with Python 3.10 or newer. The rational and symbolic-surds controls test marked lifts, numerator gcd transport, both phase gates and their literal endpoint atoms, correct admissible harmonics, and both power schedules. The uniform analytic estimate is proved in PROOF.md.
