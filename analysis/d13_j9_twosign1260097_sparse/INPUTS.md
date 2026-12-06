# Public input pins

Use the ten compact files from
[#3021 INPUTS.md at afce3509](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/INPUTS.md)
under the ten local names listed there, plus these five files:

| Local name | Immutable public source | SHA-256 |
|---|---|---|
| `shortlist-replay.py` | [#3031 band and wheel functions](https://github.com/Samsen879/a303656/blob/a3a57cd304f7408fdf56d6f6b37eea5b3f875337/analysis/d13_j9_mixed1268081_sparse/replay.py) | `67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19` |
| `shortlist-receipt.json` | [#3031 exact shortlist](https://github.com/Samsen879/a303656/blob/a3a57cd304f7408fdf56d6f6b37eea5b3f875337/analysis/d13_j9_mixed1268081_sparse/receipt.json) | `8673f0b44f5f343905233429c4ce115fffc6fe91e23e70ce6fcb0cc558cd34ee` |
| `scope-replay.py` | [#3021 pinned stock and projection reader](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/replay.py) | `811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7` |
| `singleton-replay.py` | [#3024 original dividend and CRT join](https://github.com/Samsen879/a303656/blob/f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5/analysis/d13_j9_singleton633313_sparse/replay.py) | `4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386` |
| `signed-route.json` | [#2947 original unit square gates](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/signed_route.json) | `761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551` |

The delta contains source and a compact deterministic receipt.
It needs no private files. No prior numerical verdict is rerun.
