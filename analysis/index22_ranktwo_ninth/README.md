**All 22 rank-two parents reach \(11^9\)** in the frozen index-22 seed. These are the entire \(t=8\) line on \(v=0\) and the entire \(t=6\) line on \(u=0\), with all 11 values of \(s\) on each. Each parent has \(12\cdot11^{27}\) ninth-layer roots. The exact total for these two lines is
\[
\boxed{264\cdot11^{27}
=3{,}461{,}038{,}466{,}555{,}981{,}616{,}904{,}225{,}537{,}944}.
\]

### Ninth-layer certificate

The eighth-layer zero plane projects onto one direction in the weight-2 digit. Re-splitting it gives one weight-2 coordinate \(x\) and two pure weight-3 coordinates \(y\). The next head section uses 55 Newton nodes. For the ninth-layer nonhead carry, the complete lower set has 120 nodes. Its support, with \(k,j,\ell\) at weights \(4,5,6\), is
\[
x^{\le6},\quad x^{\le4}y,\quad x^{\le2}y^2,\quad y^3,\quad
x^{\le3}k,\quad x^{\le1}yk,\quad k^2,\quad x^{\le2}j,\quad yj,\quad x^{\le1}\ell.
\]
The support follows by substituting the unreduced head sections into the integral unit graph and keeping products of valuation below 9.

Rows 28–31 vanish on the resulting chart. Row 15 has rank one in the five \(k\)-coordinates. Completing its square gives
\[
dT^2+aD^2+\beta D+c,\qquad D=\lambda(x,y).
\]
The checked binary form is anisotropic, and its completed central value is nonzero. Each parent therefore has 12 scalar pairs \((D,T)\). For every pair, the row-14 packet supplies a direction with a constant, nonzero slope among the remaining six coordinates. The direction is in the lower-weight coordinates for 242 pairs and in the weight-4 quadratic radical for 22. Each pair contributes \(11^5\) choices. The free weight-5 and weight-6 digits then contribute \(11^{10}\), followed by \(11^5\) head-kernel choices and \(11^7\) top digits.

The replay pins the original evaluator and the complete 22-parent eighth-layer coefficient ledger by SHA-256. It prints matched original \(11^9\) roots and nonextendible \(11^8\) siblings for both kinds of direction on both components. The 44 rank-three eighth-capable parents remain open at this layer. [Frozen evaluator and native catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)


### Replay

Run `python3 -B index22_ranktwo_ninth.py`. The original evaluator and all 22 specific eighth-layer packets are pinned by hashes. The 44 rank-three parents are outside this result.
