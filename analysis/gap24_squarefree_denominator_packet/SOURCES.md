# Source pins and replay

- [Prime-denominator antecedent, PR #2992](https://github.com/Samsen879/a303656/pull/2992), [pinned head c85e7801a414ab6fa9806d8c30060dc4a070da31](https://github.com/Samsen879/a303656/commit/c85e7801a414ab6fa9806d8c30060dc4a070da31). Local antecedent PROOF.md SHA-256 882c0c6032997114141e197fe6297fdcd7404d6c3d589e52f25f3445ed34cb9c.
- [Original signed coefficients and Boolean target, #2276](https://github.com/Samsen879/a303656/pull/2276). Local O4_round4_proof.md SHA-256 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775.
- [Original determinant chart, endpoint multiplier and smoothing error, #2353](https://github.com/Samsen879/a303656/pull/2353). Local README.md SHA-256 d105349bff68e429921e9b80c168f30294d365436fcd8c2bd898b59c3f032c2a.
- [Weil–Estermann bound for composite moduli, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291).

Run python3 -I -B replay.py offline with Python 3.10 or newer. The replay checks exact native residues and rational phase arguments on fixed examples. The aggregate and endpoint bounds follow from the analysis in PROOF.md.
