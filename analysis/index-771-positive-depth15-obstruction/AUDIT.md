# The #771 positive control stops one layer later

The literal positive control of [#771](https://github.com/Samsen879/a303656/tree/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts) gives a root of all 33 original rows modulo 11^14, on the gauge x[1]=2. Independently, that exact residue class has **no child modulo 11^15**. This is a new check of the successor of a named positive control. The earlier negative control at depth 13 and the three-parent census are inherited and were not rerun.

Take the actual chart alpha=(8,5,0,0) and the original positive v digits from #771's verify_raw.py. The standalone checker reconstructs the unit pivots directly from the 33 original coefficient residuals, using the exact index-12 seed in [#205](https://github.com/Samsen879/a303656/tree/532e78ebfe69eb8cc8380ba815dd1624a3e21106/analysis/r10_three_native_fifth_lift_censuses/frozen). Multiplication is the ordinary convolution, corresponding to twist=1 in the original raw control. The two scalar denominators are units at 11. The checker recovers the mod-11 radical translation directions from differences of the projected quadratic and uses the five actual free coordinates. It then solves exactly one specified pivot chain in the original 32 coordinates. The 27 pivots, original 33-row root and gauge all pass modulo 11^14. The canonical representative has SHA-256 `4d9ca147c7f4307ab62e5ec190706824d06216db3a33ad761779793c4183eb16`.

## Direct obstruction in an original coefficient row

Zero-based row 14 is the degree-15 coefficient of the weighted sum of the four squares of degree-eight polynomials. If y_(i,7) and y_(i,8) are the last two coefficients on polynomial i, that row is exactly
```
2 sum_i r_i y_(i,7) y_(i,8),  r=(705,-571,-189,55).
```
The replay evaluates it as 27377327927197620476704807043430, congruent to 5·11^14 modulo 11^15. Both terminal coefficients on each polynomial are 0 modulo 11. Therefore changing any of the 32 coordinates by multiples of 11^14 preserves this row modulo 11^15. This proves the absence of every ambient child of the specific class, even before requiring the gauge at the next digit.

As a concrete adverse test, continuing the same free-coordinate prescription and solving all 27 unit rows modulo 11^15 does produce a pivot point. It still leaves the six zero-based rows (14,15,28,29,30,31) with next digits (5,7,9,8,2,7). A pivot-only verifier would accept this point. The original system rejects it.

The independent replay relies on the original coefficient system and the pinned raw-control inputs, with the #749 and #756 count procedures kept out of the bounded execution. This obstruction concerns one exact mod-11^14 root class. It neither changes #771's stated depth-14 totals nor bounds how many other classes continue at depth 15. No integral Gram or global residual conclusion follows. ANCHORS.json updates only this edge and records the other priority boundaries as inherited.

## Replay

Run `python3 -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. Optional source arguments in ANCHORS.json order authenticate the public blobs, including the complete frozen seed JSON. No full census or nested archive is needed.
