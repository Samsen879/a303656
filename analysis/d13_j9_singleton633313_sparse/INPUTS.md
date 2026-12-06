# Public compact inputs

Use these exact bytes with the local names below. No raw or private
prerequisite is needed. The executable checks the SHA-256 pins.

| Local name | Immutable source | SHA-256 |
|---|---|---|
| `singleton.json` | [#3021 singleton receipt](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/singleton.json) | `cb157fc0f301dddc4082d63737f9385b4f173da6b1fd3498f6c6fdba7b62e679` |
| `signed-route.json` | [#2947 original unit gates](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/signed_route.json) | `761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551` |
| `stocks.json` | [#2947 exact stock](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json) | `4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa` |
| `handoff.json` | [#3016 fixed-U height and dividend](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json) | `06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65` |

The sign-17 Hensel root is the exact published entry of the
[#2757 projection](https://github.com/Samsen879/a303656/blob/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window/inputs/qp3_cross_phase_receipt.json.xz)
inherited by #3021. The code uses only its residue mod (3^{19}).
The source signed-route iteration phase is irrelevant to the
unit square gate transfer explained in the proof.
