# Exact H91 CRT sign-mask menu

The pinned input is the publicly available synthetic test menu from A303656 [draft #2728](https://github.com/Samsen879/a303656/pull/2728), whose [published checker](https://raw.githubusercontent.com/Samsen879/a303656/e580ca45377122cd71ce026aa8011918609a0724/analysis/h91-crt-signmask-dynamic-program/check_dp.py) is pinned at commit `e580ca45377122cd71ce026aa8011918609a0724`. The fetched upstream file matched its published SHA-256 `bee62bb98f1d72ec54b3df4de62b9d44b049cd2481e1f09b2b9823decfd6f762`. The pin contains the three primary moduli 8, 9 and 5, the ordered four signs, intercept 2, the local cell rule, and all five order tests.

For each modulus m, the published domain includes all first coordinates smaller than m and only even second coordinates smaller than m. The CRT reconstructs each coordinate modulo 360. Lean proves that projection recovers each local coordinate, that the reconstructed address list has no duplicates, and that the intersection of local masks agrees with the five signed gcd-order tests applied directly at a reconstructed address.

The compressed count uses the exact mask as the bin key. The reusable convolution theorem proves that intersecting the masks and multiplying their counts represents the actual product address list. The survivor rule gives one contribution to each address when its exact mask has any bit set. Lean proves duplicate-free survival and gives an explicit control at address `(2,60)`, where both `++` and `+-` survive and the address occurs once.

| Finite total | Count |
| --- | ---: |
| CRT addresses | 21,600 |
| Distinct surviving addresses | 462 |
| Addresses with multiple surviving signs | 18 |
| Address-sign incidences | 480 |

The genuine global nonzero bins, in mask-number order, are `1:108 2:114 3:6 4:108 5:6 8:114 12:6`. The zero bin has 21,138 addresses. The false certificate replaces one local mask 3 and one mask 12 at modulus 8 with one mask 15 and one mask 0. Its total and each local sign marginal stay equal, as do the four global marginals of 120 apiece. Even after recomputing the entire forged convolution consistently, it gives 459 distinct survivors. Lean rejects its joint bins.

## Replay

Use Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, and Python 3.8 or newer. All tools run from the extracted directory. The included Lean toolchain pin also works with Elan.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The replay checks hashes, compiles Lean from source, audits theorem dependencies, runs the file-based checker on genuine and false certificates, and enumerates all CRT addresses with a Python standard-library oracle. Each certificate has four lines for moduli 8, 9 and 5 and the final grid. Each line gives counts for masks 0 through 15. If the immutable upstream checker is available separately, `python3 -IB oracle.py --upstream /path/to/check_dp.py` also checks its pin and compares the source menu literals.

The formal application is the draft's finite CRT test menu. The draft's separate native prime controls and its physical-cap proofs have their own scope.
