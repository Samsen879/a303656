# Immutable public inputs

Place these files in a flat directory with the given local names.
Each file is byte-pinned, including final newlines. There are no
private or raw dependencies in this increment.

| Local name | Public immutable source | SHA-256 |
|---|---|---|
| `scope.json` | [#3021 pair map](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/scope.json) | `0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1` |
| `singleton-replay.py` | [#3024 pinned CRT and original input functions](https://github.com/Samsen879/a303656/blob/f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5/analysis/d13_j9_singleton633313_sparse/replay.py) | `4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386` |
| `singleton-receipt.json` | [#3024 separate singleton exclusion](https://github.com/Samsen879/a303656/blob/f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5/analysis/d13_j9_singleton633313_sparse/receipt.json) | `b2cda148b598872b0a70d791695bfa59500071b30f7380a1f7122cd966c0fd21` |
| `singleton.json` | [#3021 original signed gate projection](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/singleton.json) | `cb157fc0f301dddc4082d63737f9385b4f173da6b1fd3498f6c6fdba7b62e679` |
| `signed-route.json` | [#2947 fixed-U square gates](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/signed_route.json) | `761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551` |
| `stocks.json` | [#2947 original stock](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json) | `4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa` |
| `handoff.json` | [#3016 same receiver, height and dividend](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json) | `06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65` |

The held-out old block-31 class and the residual prime floor are
inherited proved premises from the signed transfer. The pair replay
checks their application to the four remaining classes. It does
not recompute the old unit products or the prior singleton verdict.
