**Audit passed for the P6 asymptotic refund above frozen #1529.** I independently reconstructed the physical winner weights, verified both strict mod-43 refunds, and reproduced the strict whole-window cap **224.201827084073 ppm**. I found no double spend of the old three-row projection. This audit uses the inherited #1529 actual-integer transfer and does not certify P6’s separate finite starting points. [Frozen #1529 score](https://github.com/Samsen879/a303656/pull/1529/files).

### Why the refund is new

The frozen score uses the mod-43 histogram to bound the variance and support of the normalized seven-row survival mass \(R\). It then passes \(K_7[1+V/(\ell b)]\) to the terminal envelope, with \(b=1+V/(1-\ell)\). The pinned score has no mod-43 Jensen deduction.

For that same \(\ell,V\), the identity
\[
Q(x)-\frac1x=\frac{(x-\ell)(x-b)^2}{\ell b^2x}
\]
defines a quadratic \(Q\), and \(\mathbb E Q(R)\le 1+V/(\ell b)\). Truncating the nonnegative slack to \(x>b\) gives a convex function \(\psi\), so the additional deduction is \(\mathbb E\psi(\mathbb E[R\mid t_{43}])\). This deducts slack in the inverse-moment majorant while keeping the original variance and support inputs.

The chooser reads none of \(t_{43}\). After fixing a native seed and phase, its surviving \(v\bmod5\) labels lift uniformly to \(v\bmod7\) for the 43 channel, with the same \(u\bmod315\). The other six target coordinates average their row factors to one for each fixed exponent pair. This gives \(\mu_t=(43/42)(1-H_t/(7k))\) without assuming independent label images across primes. The even and odd refunds apply to disjoint winner classes and each is deducted once from the original score.

### Independent exact replay

I evaluated all \(3{,}220{,}063\) literal five-prime addresses per slice, using the original eligibility and earliest-phase tie rule. The reconstructed full winner \((\phi,k)\) histogram matched the published hash `265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0`. Among the **695,533,608** slice-address occurrences, **356,478,558** have even \(c+d\) and **339,055,050** have odd \(c+d\). Slices 71 and 179 each have **2,926,636** even-phase winners.

Separately, I rebuilt the literal 315-column survivor counts and checked the exact projection and refund gates on **2,249,280 states per parity**. The maxima of the integer \(b\)-gate tests, whose threshold is \(10^{18}\), were `997759995289075900` and `997722770607818444`.

| Winner phase | Minimum integer \(J\) | Strict inverse refund used | Score decrement, \(10^{-18}\) units |
|---|---:|---:|---:|
| Even \(c+d\) | 31,529,377 | \(759/10^9\) | 149,656,799 |
| Odd \(c+d\) | 51,873,836 | \(1285/10^9\) | 253,371,525 |

The exact lower refunds before the conservative thresholds are \(31529377/41524211104000\) and \(12968459/10090765253125\), respectively. Both exceed the thresholds strictly.

The original global score sum is `155940044968311763172` on the \(10^{-15}\) grid. The even- and odd-phase deductions, after conversion to the \(10^{-18}\) grid, are `53349439902415842` and `85906895077451250`. The new exact upper-bound numerator is therefore
\[
155939905711976783304908
\quad\text{over}\quad 695533608\cdot10^{18}.
\]
Its gap below the claimed ceiling, expressed in this common numerator, is **629,720,476**. The fixed-slice ceilings also replayed strictly: **225.001625411569 ppm** for even residues, worst at 118, and **226.886806759915 ppm** for odd residues, worst at 71 and 179.

All 68 staged hashes passed. The numerical replay used the frozen slice scores and independently rebuilt their physical winner weights. I found no flaw in the audited asymptotic refund.