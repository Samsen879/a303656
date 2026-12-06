# Source pins and offline replay

- [Signed-endpoint coupling, exact #3023 head bebc6b15418240e9a7d2dcc1d4274ff8edb5f341](https://github.com/Samsen879/a303656/commit/bebc6b15418240e9a7d2dcc1d4274ff8edb5f341). Local source matched public SHA-256 entries bd9b65183eb0707cf7dac64bee7aa4a79b9df90837f24f1b31f7d10ee5aacd5b (proof) and 3ba2195208a718cee9eddfc243b0177fafaf755fee1c439107f6ccb992daf889 (replay).
- [Turning survivor marks, #3018](https://github.com/Samsen879/a303656/commit/cc0989183b8f2375167f3bfd83b07d09dc3d3fa2), [bulk survivor balance, #3020](https://github.com/Samsen879/a303656/commit/6f489fb), and [native annulus and high localization, #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8).
- [Literal endpoint cutoffs and smoothing, #2353](https://github.com/Samsen879/a303656/pull/2353) and [original signed Brun coefficients, #2276](https://github.com/Samsen879/a303656/pull/2276).
- [Prime number theorem in fixed arithmetic progressions](https://abel.math.harvard.edu/~elkies/M229.26/index.html), used only for the size of the full eligible block.

Run python3 -I -B replay.py offline. It compares direct mark projection with the three-term incidence formula on every hit shift, using exact rational arithmetic, a complete native block, both phases and both disk exponentials. It also checks actual retained frequencies and literal endpoint equalities. The uniform estimate is proved analytically.
