# Pinned sources and exact replay

- [Fixed-base antecedent, #3006](https://github.com/Samsen879/a303656/pull/3006), [exact head 931c412fc923108e1ea9810c5c46a1b39ee40d56](https://github.com/Samsen879/a303656/commit/931c412fc923108e1ea9810c5c46a1b39ee40d56). The local antecedent matches public SHA-256 entries 1a758f165e1f303b96a1fc613026b8a3480cfb136b2e85a2a891c8251b783bfa for PROOF.md and 77359a00e46a6f1e7c795a81c18446445ebe5302830a73ae42397dc5a4f6d46a for replay.py.
- [Original signed coefficients, #2276](https://github.com/Samsen879/a303656/pull/2276). Local O4_round4_proof.md SHA-256 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775.
- [Literal physical endpoints and exact multiplier, #2353](https://github.com/Samsen879/a303656/pull/2353). Local README.md SHA-256 d105349bff68e429921e9b80c168f30294d365436fcd8c2bd898b59c3f032c2a.

Run python3 -I -B replay.py. It uses integers and exact rational arithmetic and tests the nonempty high bands, marked residues, signed optional coefficient, geometric cancellation, the native pullback and the literal endpoint conventions. The uniform estimates are analytical in PROOF.md.
