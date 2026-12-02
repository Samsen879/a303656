# Source pins and offline replay

- [Dense bulk problem, #3029 exact head a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8). The local proof and replay match public SHA-256 entries 60d7e9d87cbf607900fbf177afff17bae2a1f11fc2dd564a7b762ef26a6dddac and f0f8a7342fa26439207a7ed552b2d5c83455e78c48f82361fb671b82ce464651.
- [Original signed Brun bins, #2276](https://github.com/Samsen879/a303656/pull/2276). Local O4_round4_proof.md SHA-256 826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775.
- [Literal physical endpoints and smoothing, #2353](https://github.com/Samsen879/a303656/pull/2353) and [native annulus and numerator kernel, #3015](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8).
- [Mohan Nair and Gérald Tenenbaum, Short sums of certain arithmetic functions, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).

Run python3 -I -B replay.py offline. It compares the exact marked derivative with original monomial enumeration, checks a genuine truncation defect, and verifies full-projection lift counts and literal endpoint controls in both phases. The analytic estimate applies only to the full-removal projection.
