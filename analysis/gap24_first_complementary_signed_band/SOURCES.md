# Source pins and offline replay

- [#3042, lower edge and far completion, exact head 630b01b6423638b0127076440c9d619bb151f595](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595). The pinned proof SHA-256 is eb8d069a8a7a1ed9932480fa0ec6f43fb486dddd0dbd0a6cf2496c0d8a91c539.
- [#3039, fixed-resultant divided forms and joint completion, exact head ac0d2d706367cb8e181bb64ebb42244d54df0749](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749).
- [#3029, original signed projected numerator identity](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) and [#3015, geometric numerator kernel](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8).
- [#2353, native half-open window and literal endpoint multipliers](https://github.com/Samsen879/a303656/pull/2353) and [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).

Run python3 -I -B replay.py. The script uses rational arithmetic to enclose the actual band and endpoint radii, verifies the original prime assignments and signs, and tests vanishing-regime and adverse-regime endpoint chords. It separately verifies both equality cuts and the clipped dyadic near ledger. The uniform analytic estimates are proved in PROOF.md.
