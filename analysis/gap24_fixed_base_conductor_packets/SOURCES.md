# Source pins and replay

- [Varying-numerator antecedent, #3000](https://github.com/Samsen879/a303656/pull/3000), [exact head a3983935d4ea6410f339b8fdf30ee6ced1f5c912](https://github.com/Samsen879/a303656/commit/a3983935d4ea6410f339b8fdf30ee6ced1f5c912). Local PROOF.md and replay.py match the published SHA-256 entries 77264227c9329a4e74d894a15e4d10297cccd49471730bacaa29b321fa80d1ab and c81de464086c4bc2a43c9981d76abb1eff33e0760727482d765b45bcc1440dfc.
- [Original signed coefficients, #2276](https://github.com/Samsen879/a303656/pull/2276). Local O4_round4_proof.md SHA-256 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775.
- [Literal windows and endpoint smoothing, #2353](https://github.com/Samsen879/a303656/pull/2353). Local README.md SHA-256 d105349bff68e429921e9b80c168f30294d365436fcd8c2bd898b59c3f032c2a.
- [Weil–Estermann estimate, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291).

Run python3 -I -B replay.py offline. The verifier uses integer arithmetic, exact rational phase arguments and cyclotomic reductions. It checks the new marked identities and exact endpoints on native rows. The estimates are analytical in PROOF.md.
