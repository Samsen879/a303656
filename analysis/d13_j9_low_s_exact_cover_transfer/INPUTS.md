# Public input pins

Place these exact files in a separate directory using the local
names below. The replay expects the original bytes, including final
newlines. The file list follows immutable commits.

| Local name | Public source | SHA-256 |
|---|---|---|
| `projection.xz` | [#2757 projection](https://github.com/Samsen879/a303656/blob/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window/inputs/qp3_cross_phase_receipt.json.xz) | `c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144` |
| `order-caps.zip` | [#2757 inherited prime-floor proof](https://github.com/Samsen879/a303656/blob/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window/inputs/D13_fixed_U_mixed_q_order_caps.zip) | `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957` |
| `stocks.json` | [#2947 exact residual stocks](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json) | `4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa` |
| `handoff.json` | [#3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json) | `06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65` |
| `block33-fold.json` | [#3016 whole fold](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/fold.json) | `a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37` |
| `block33-scope.json` | [#2988 exact eight lanes](https://github.com/Samsen879/a303656/blob/23bdadf34e1cb363b71da8996e6250a1bf5afd5d/analysis/d13-j9-block33-eight-lanes-and-first-tile/scope.json) | `461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e` |
| `signed-bounds.json` | [#2988 signed bounds](https://github.com/Samsen879/a303656/blob/23bdadf34e1cb363b71da8996e6250a1bf5afd5d/analysis/d13-j9-block33-eight-lanes-and-first-tile/bounds.json) | `3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec` |
| `block30-fold.json` | [#2984 whole fold](https://github.com/Samsen879/a303656/blob/588da7b3ceb1565da717af69d9551723bcea9454/analysis/d13-j9-block30-smaller-factor-closure/fold.json) | `0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6` |
| `block30-tail.json` | [#2984 stock-bound final receipt](https://github.com/Samsen879/a303656/blob/588da7b3ceb1565da717af69d9551723bcea9454/analysis/d13-j9-block30-smaller-factor-closure/tile-23.json) | `b445731e5bd79544d4c43b74311eac8edf7ae0e3e932329fd9bbfc8d7f5c8e0b` |
| `block31-fold.json` | [#2968 whole fold](https://github.com/Samsen879/a303656/blob/f5627d0e43a83b5bd25fe0f29c7759d389a0a5cc/analysis/d13-j9-block31-smaller-factor-closure/fold.json) | `70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7` |

The uncompressed projection is independently pinned at
`82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034`.

## Private prerequisites and inherited verification

No private file is needed to reproduce this 74-key transfer.
The earlier full signed-allocation handoff used
`D13_fixed_U_qp3_cross_phase_compression.zip` and
`D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip`.
For this replay their needed members have the exact public
representations above. Neither original archive is bundled.
The preexisting unit-product proofs and residual-prime floor are
authenticated premises here. Regenerating their individual engine
products is outside this scope and is described in their original
replays.

## Optional singleton gate

The separate singleton refinement takes one additional **public** file,
[signed_route.json at #2947](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/signed_route.json).
Save it as `signed-route.json`. Its SHA-256 is
`761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551`.
This byte-pinned route supplies only the two original two-square residue
sets in the base (e/F) coordinate. Its iteration phase and clip
geometry play no role in the transfer.
