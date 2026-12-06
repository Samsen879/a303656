**Exactly 77 of the 121 sixth-capable mod-\(121\) parents reach \(11^7\)** in the frozen index-22 seed. The original-coordinate count is
\[
22\cdot11^{22}+33\cdot11^{18}+22\cdot11^{19}
=\boxed{1{,}792{,}389{,}463{,}771{,}685{,}108{,}150{,}337}.
\]

| Surviving stratum | Parents | Roots modulo \(11^7\) per parent |
|---|---:|---:|
| Rank two, \(t=8\) on \(v=0\) or \(t=6\) on \(u=0\) | 22 | \(11^{22}\) |
| Rank three, \(a=2,5\) on \(v=0\) or \(a=0\) on \(u=0\) | 33 | \(11^{18}\) |
| Rank three, \(a=6\) on \(v=0\) or \(a=9\) on \(u=0\) | 22 | \(11^{19}\) |

Every listed parameter includes all 11 values of \(s\). Each surviving rank-three parent has exactly one surviving scalar branch from layer six.

### Seventh-layer certificate

The replay solves the sixth-layer head carries coefficientwise using the unchanged head matrix. It keeps the resulting polynomial section unreduced. After this substitution, write \(u,y,k\) for the free coordinates of the \(p^2,p^3,p^4\) digits. At the precision \(p^7\), the nonhead packet needs only monomials of the following types:
\[
u^{\le4},\qquad u^{\le2}y_j,\qquad y_i y_j,\qquad u^{\le1}k_j.
\]
In the integral unit graph, the increments at weights \(2,3,4\) have precisely these possible products below weight 7. This gives 75 Newton nodes per rank-two chart and 51 per rank-three chart.

- **Rank two.** Rows 28–31 vanish. Row 15 completes to an anisotropic binary quadratic with central value zero. Its zero set is therefore an affine five-plane in \((u,y)\), and row 14 vanishes on it. All five \(k\)-digits are free.
- **Rank three.** Row 29 is constant on each complete scalar chart. Its nonzero values exclude that chart. On survivors, row 28 is either a nonconstant affine equation in \((u,y)\) or identically zero. Row 15 has a fixed nonzero slope in \(k\), leaving three \(k\)-digits free.

The next digit uses the same full-row-rank head matrix, and the top digit is free. The checker reconstructs all 187 sixth-layer charts, checks their previous total, and tests the original equations on matched seventh-layer roots and nonextendible sixth-layer roots above the same mod-\(121\) parents. [Frozen native catalog and evaluator](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)


### Replay

Run `python -B index22_full_seventh.py`. This classifies the whole stated seed up to level seven only.
