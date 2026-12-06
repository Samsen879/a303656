# Effective squareclass rank for arbitrary finite reflected H91 supports

For the exact Pell unit and quartic W in [#3157](https://github.com/Samsen879/a303656/commit/ee8c0adff02c7e3f470f4ed4fc5adabcf5e1fca9), remove every even multiplicity and keep each odd offset once. The theorem applies to a nonempty parity support invariant under reflection. Write m for its size and h for its maximum absolute value, allowing the singleton {0}. If n≥(2m+1)h+ceil((19m+12)/52), then the product is not a rational square.

The argument and constants are in the module docstring. In particular, the square-root coefficients are rational integers by reflection and the all-orders integral local series. Each factor has four distinct roots: the two quadratic factors have distinct complex linear coefficients 178±sqrt(−17600), neither equal to ±2. Different shifts cannot share a root because the unshifted root moduli are between 1/50000 and 50000, and adjacent shift scales differ by at least gamma²>2^52. Thus the full reciprocal polynomial cannot be the square of its integral reciprocal approximation Q. Since P−Q² is nonzero and reciprocal of formal degree 4m, has zero initial coefficients through degree m, and is symmetric about degree 2m, the first nonzero discrepancy k is in (m,2m]. It agrees up to a factor 2 with the first nonzero coefficient d_k of sqrt(P)−Q.

For B=512V, |d_j|≤2^(m+1)B^j for j>m, via Cauchy and the reflected coefficients. The given onset makes Y>2B and Y>2^(m+3)B^(2m+1). Hence the tail relative to the first nonzero term has absolute size less than 1/2, since that first coefficient is a nonzero integer. Also Y^(k−m)>2^(m+2)B^k for all m<k≤2m: the V exponent satisfies (2m+1)(k−m)≥k, and the extra base-2 exponent budget is at least 19m+12≥m+2+9k. Consequently the exact positive root differs from the integer trace value by a nonzero amount of absolute value less than one. No asymptotic or modular substitution is used.

For the eight offsets {±1,±3,±4,±7}, the first-gap estimate reduces the uniform n≥123 to n≥65; literal frozen ladder controls include one local square residue at 1153 and global failure. For r≥1, all nonempty subsets of the reflected pairs with offsets 1 through r obey the maximum uniform threshold at t≥4r²+2r on the original E+St progression. Indeed the extra integer allowance is at most r and S≥1. This gives r independent rational square classes. The result does not classify Gaussian norms or find a tenth witness.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_reflective_squareclass_rank.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
