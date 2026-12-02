# Source pins and exact offline replay

- [Turning survivor antecedent, #3018](https://github.com/Samsen879/a303656/pull/3018), [exact head cc0989183b8f2375167f3bfd83b07d09dc3d3fa2](https://github.com/Samsen879/a303656/commit/cc0989183b8f2375167f3bfd83b07d09dc3d3fa2). Local PROOF.md and replay.py matched the public SHA-256 entries afabc11ec8cb5c2bb7b7494716a2c43ae857f29a08d15203240bb420f9c369b3 and 767f1d8e53ff1bb0001deaefe996f4b84f09692783095e08f6e3e730e62b2775.
- [High geometric localization, #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8), [original signed coefficients, #2276](https://github.com/Samsen879/a303656/pull/2276), and [literal endpoint cutoffs, #2353](https://github.com/Samsen879/a303656/pull/2353).
- [Prime number theorem in fixed arithmetic progressions](https://abel.math.harvard.edu/~elkies/M229.26/index.html), used only for the availability of the selected split prime.

Run python3 -I -B replay.py offline. The controls use exact rational arithmetic for the native bulk plateau, projected quadratic displacement, original signed lifts, and both phase-specific endpoint atoms. PROOF.md establishes the pointwise estimate.
