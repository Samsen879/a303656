# Source pins and offline replay

- [Turning survivor proof, exact #3018 head cc0989183b8f2375167f3bfd83b07d09dc3d3fa2](https://github.com/Samsen879/a303656/commit/cc0989183b8f2375167f3bfd83b07d09dc3d3fa2). Local PROOF.md SHA-256 afabc11ec8cb5c2bb7b7494716a2c43ae857f29a08d15203240bb420f9c369b3 matches the public manifest.
- [Bulk survivor proof, #3020 commit 6f489fb](https://github.com/Samsen879/a303656/commit/6f489fb). Local PROOF.md SHA-256 c0f946880340b5ecde9beaeefabf5a5eb07a3869fa52c21b09046c37be54683e matches the public manifest.
- [Geometric localization, #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8), [literal multipliers and endpoints, #2353](https://github.com/Samsen879/a303656/pull/2353), and [original signed Brun coefficients, #2276](https://github.com/Samsen879/a303656/pull/2276).
- [Prime number theorem in fixed arithmetic progressions](https://abel.math.harvard.edu/~elkies/M229.26/index.html), used to supply disjoint prime pairs.

Run python3 -I -B replay.py offline. The controls check exact rational endpoint radii, nonempty modes on two pairwise-coprime semiprimes, both phase labels, optional signs and literal endpoint atoms. The uniform estimates are analytical.
