# Public inputs

Use the ten compact public input files and names listed in
[#3021 INPUTS.md](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/INPUTS.md).
Also use three of the additional pinned inputs from
[#3031 INPUTS.md](https://github.com/Samsen879/a303656/blob/a3a57cd304f7408fdf56d6f6b37eea5b3f875337/analysis/d13_j9_mixed1268081_sparse/INPUTS.md):
`scope-replay.py`, `singleton-replay.py`, and `signed-route.json`
under those names. The table below gives the three additional files
for this delta.

| Local name | Immutable source | SHA-256 |
|---|---|---|
| `shortlist-replay.py` | [#3031 band and wheel code](https://github.com/Samsen879/a303656/blob/a3a57cd304f7408fdf56d6f6b37eea5b3f875337/analysis/d13_j9_mixed1268081_sparse/replay.py) | `67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19` |
| `shortlist-receipt.json` | [#3031 exact inventory and closure](https://github.com/Samsen879/a303656/blob/a3a57cd304f7408fdf56d6f6b37eea5b3f875337/analysis/d13_j9_mixed1268081_sparse/receipt.json) | `8673f0b44f5f343905233429c4ce115fffc6fe91e23e70ce6fcb0cc558cd34ee` |
| `two-sign-receipt.json` | [#3033 two signed closures](https://github.com/Samsen879/a303656/blob/678122d17140f41790d4c2ba4cf21234da04596c/analysis/d13_j9_twosign1260097_sparse/receipt.json) | `3bb1d7144d3c5251519d99a929fa4b45ffba504c4f0b4ef95b41f1390215a01c` |

The delta contains only source and a compact deterministic receipt.
No raw or private prerequisites are needed.
