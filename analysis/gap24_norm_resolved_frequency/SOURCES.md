# Source pins and exact replay

- [#3049, continuous signed transition, exact head f6ca59fdd2cc36381da34b1f614e66531ed0366a](https://github.com/Samsen879/a303656/commit/f6ca59fdd2cc36381da34b1f614e66531ed0366a). The pinned proof SHA-256 is 7abf05f5264cc6c4617fb8f0fdcccfdd842819a43b661f3f212e4d26f4976d01.
- [#3039, marked determinant completion and fixed-resultant near estimate](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749).
- [#3047, paired plateau multiplier](https://github.com/Samsen879/a303656/commit/801ef197eb21b2bdd0f68b0dd72a46dbe55dfe4e) and [#3042, upper-frequency estimate](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595).
- [#3029, original projected numerator identity](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) and [#2353, original endpoint multipliers and atom convention](https://github.com/Samsen879/a303656/pull/2353).

Run python3 -I -B replay.py. It uses only integer and rational arithmetic. The two native top families fall on opposite sides of the norm split and support exact harmonics in the lower band. It checks both phases, all four true prime assignments, the inverse class in both pivot charts, every signed projection, and both equality cuts. The mathematical estimates are in PROOF.md.
