# Source pins and exact replay

- [Complete turning block, exact #3026 head 1d3afeb12eea7127d5f45b18b6630e65e6e201e2](https://github.com/Samsen879/a303656/commit/1d3afeb12eea7127d5f45b18b6630e65e6e201e2). Local proof and replay match public SHA-256 entries 893679276cfd224cde107faa1dcb5ada099de1b58fbe05c9c9bb4509fcbb4b57 and 54287576bf9b5fdd8ec4210c5f24d24695cb300a1827b945f36183c80b4d5c21.
- [Bulk termwise survivor bound, #3020](https://github.com/Samsen879/a303656/commit/6f489fb) and [signed endpoint packets, #3023](https://github.com/Samsen879/a303656/commit/bebc6b15418240e9a7d2dcc1d4274ff8edb5f341).
- [Geometric localization and native annulus, #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8), [literal multiplier, #2353](https://github.com/Samsen879/a303656/pull/2353), and [original signed Brun coefficients, #2276](https://github.com/Samsen879/a303656/pull/2276).
- [Fixed-modulus prime count](https://abel.math.harvard.edu/~elkies/M229.26/index.html), used only for block size and an optional logarithmic strengthening of the near count.

Run python3 -I -B replay.py offline. The finite checks use exact rational arithmetic on a native complete semiprime block. The analytic uniform bound and the sufficient missing incidence estimate are in PROOF.md.
