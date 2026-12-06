# Source pins and exact replay

- [#3066, all nonzero balanced bulk harmonics, exact head 6d807438f67e87e01c70657f0e652c2429ac0e2e](https://github.com/Samsen879/a303656/commit/6d807438f67e87e01c70657f0e652c2429ac0e2e). Proof SHA-256 a5757354cad80492671ddfb7a43a9c95ed39111e6a0df10aefa9e54fcb602ff1.
- [#3032, original signed two-variable Brun extraction](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d) and [#2276, original Brun support](https://github.com/Samsen879/a303656/pull/2276).
- [#3062, affine bottom completion and shared-pivot summation](https://github.com/Samsen879/a303656/commit/6b060c3cdd301d9a0aef3e6f5158d8e5b915f388), [#3039, fixed-resultant near count and marked CRT](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749), and [#3058, physical near pooling](https://github.com/Samsen879/a303656/commit/e0357cd5461c5734fddc17a440846d15025556fb).
- [#3029, original projections](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) and [#2353, literal physical cuts and endpoint profiles](https://github.com/Samsen879/a303656/pull/2353).

Run python3 -I -B replay.py. The exact controls use the unequal pair 5 and 257, both phases, both endpoint supports, and all arrangements of shared and unshared pivot primes. They include the original signed lift factors, a low-degree signed optional subtotal, false coarse conductor marks, and exact sums over disjoint unequal-scale dyads. The analytic argument is in PROOF.md.
