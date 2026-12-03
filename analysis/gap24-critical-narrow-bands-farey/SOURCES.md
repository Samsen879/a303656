# Verification and dependency notes

The result concerns the exact projected native F3 covariance within the two original phases and the stated start-length and anchor regime, not all critical frequencies, all starts outside that regime, the Boolean minorant, or the conjecture.

Dependencies: [projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) for the residual, [common pivot estimates #3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d) for the absolute first mass and fixed-pivot weight bound, and [#3106](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5) for Fourier expansion of the optional Brun weight. The per-mode joint completion in the native F3 sector retains the factor sqrt(gcd(h,qQ)); the proof separately accounts for q-divisible frequencies and collision corrections.

Shortest replay in this folder:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_INDEPENDENT.txt -
```
The second replay includes the original two marked phases and the physical endpoints. The third is an independent check of Farey multiplicities including a zero-width rational singleton, true anchor divisibility, and exact rational exponent margins. These control the proof ingredients without asserting a finite simulation establishes the theorem.

The independent Wave 433 audit in this folder checks the exact pre-correction #3155 head, and the proof now carries its inherited beta/2 < b < beta covariance restriction. Reproduce the finite controls with `python3 -I -B A303656_Wave433.py`. For optional byte-pin verification use the pre-correction PROOF.md at fd6392849e4a26083553d5c20b7aa9f998251345, not this scope-corrected copy.
