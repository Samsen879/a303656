# Public input pins

Use the ten compact public files listed in
[#3021 INPUTS.md at afce3509](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/INPUTS.md),
with its ten specified local names. In particular that list gives the
compressed projection, exact stocks, authenticated order-cap proof,
signed bounds and three old unit folds. Its optional signed route
becomes a required input in this delta.

Place the following additional files in the same flat directory.
The Python verifier checks the byte digests.

| Local name | Public immutable source | SHA-256 |
|---|---|---|
| `scope-replay.py` | [#3021 band support verifier](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/replay.py) | `811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7` |
| `scope.json` | [#3021 signed key map](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/scope.json) | `0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1` |
| `pair-receipt.json` | [#3027 prior closure](https://github.com/Samsen879/a303656/blob/77c7a00e8d28a0690f9e5175dfe4c0d9ab576176/analysis/d13_j9_pair633313_sparse/receipt.json) | `83216a7732a4b89cec4f450cb6ae1ea772e8d914e6df3b0fb1ddaffa5590a929` |
| `singleton-replay.py` | [#3024 wheel and dividend functions](https://github.com/Samsen879/a303656/blob/f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5/analysis/d13_j9_singleton633313_sparse/replay.py) | `4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386` |
| `signed-route.json` | [#2947 unit square gates](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/signed_route.json) | `761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551` |

No input is bundled here. The older numerical replays are only
authenticated as premises. The receipt's shortlist is a compact
read-only result, with no private input or raw candidate stream.
