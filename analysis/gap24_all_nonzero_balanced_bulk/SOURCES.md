# Source pins and offline replay

- [#3062, natural-scale affine bottom pivot, exact head 6b060c3cdd301d9a0aef3e6f5158d8e5b915f388](https://github.com/Samsen879/a303656/commit/6b060c3cdd301d9a0aef3e6f5158d8e5b915f388). The pinned proof SHA-256 is a87a329da1371843b98d6d4dbc47714cfbb0f394bb6404e589422bb92cd29402.
- [#3058, signed whole-interval endpoint kernels and pooled displacements, exact head e0357cd5461c5734fddc17a440846d15025556fb](https://github.com/Samsen879/a303656/commit/e0357cd5461c5734fddc17a440846d15025556fb).
- [#3054, norm branches and weighted top completion](https://github.com/Samsen879/a303656/commit/8afff655f5a3aa97f33b0d493dc263dbdce3ddbe) and [#3039, marked CRT completion and fixed-resultant bound](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749).
- [#3029, original projected signs and harmonic normalization](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) and [#2353, literal profile and half-open physical window](https://github.com/Samsen879/a303656/pull/2353).

Run python3 -I -B replay.py. It uses integer and rational arithmetic. Native fixtures check the first nonzero harmonic of each projected period and both phases, multiple swept periods at true crossings, and a far small-top row with an exact shared-conductor false mark after dropping the extra digit. The synthetic quarter-turn test checks exact period cancellation in the signed finite numerator sum. PROOF.md gives the uniform argument.
