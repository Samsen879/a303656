**Exactly 121 mod-\(121\) parents of the frozen index-22 seed reach \(11^6\)**, with **\(1{,}353{,}081{,}695{,}292{,}609{,}424{,}967=165\cdot11^{16}+22\cdot11^{19}\)** original-coordinate roots. Both components are covered.

| Component | Rank-three \(a\) with one root | Rank-three \(a\) with two roots | Rank-two parents reaching \(11^6\) |
|---|---|---|---|
| \(v=0\) | \(2,6\) | \(4,5,9\) | All 11 at \(t=8\) |
| \(u=0\) | \(9\) | \(0,4,8\) | All 11 at \(t=6\) |

Every listed \(a\) has all 11 values of the radical coordinate \(s\), with the stated number of roots in the remaining scalar gate. Both rank-two \(t=0\) lines fail completely.

### Sixth-layer certificate

Carry the fifth-layer head matrix \(J\) forward with its original rows. The fifth-layer third digit is affine in free parameters \(\xi\). Its fourth-digit section is a quadratic integer polynomial in \(\xi\), plus the free kernel parameters \(\eta\). The replay constructs that polynomial by solving \(J\) against each coefficient of the old head carry. It retains the unreduced parent sections and integer Newton evaluation.

After substituting this section, the new nonhead carries are recovered from monomials of degree at most three in \(\xi\), together with \(\eta_j\) and \(\xi_i\eta_j\). Indeed the two coordinate increments have factors \(p^2\) and \(p^3\). At precision \(p^6\), a product of two \(p^3\) increments or three \(p^2\) increments vanishes. The original rows give the following exact reductions.

- **Rank three:** row 28 is quadratic in one coordinate of \(\xi\). For each of its roots, row 15 gives one nonzero affine constraint on \(\eta\). This leaves \(p^5\) pairs \((\xi,\eta)\) per scalar root.
- **Rank two, \(t=0\):** rows 15 and 28 are incompatible affine equations in \(\xi\) for every parent.
- **Rank two, \(t=8\) or \(6\):** row 15 completes to an anisotropic binary quadratic with zero central value. Its zero set is an affine two-plane in \(\xi\). On that plane row 14 vanishes for every \(\eta\), and all five kernel parameters remain free. This gives \(p^7\) pairs.

In each compatible pair, the next digit solves the same full-row-rank head system \(J\), and the top digit is free. The resulting weight is \(p^{14-r}\) for old rank \(r\). The replay checks one genuine sixth-layer root and a fifth-layer root with an inconsistent original lift system above the **same mod-\(121\) parent**, on each component at each live rank. [Frozen native catalog and evaluator](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)


### Replay

Run `python -B index22_full_sixth.py`. This published scope is limited to the mathematical hypotheses above.
