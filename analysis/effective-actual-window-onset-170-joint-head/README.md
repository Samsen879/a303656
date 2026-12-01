# Effective actual-window bound from log-log exponent 170

**The joint 43/127 refund lowers the sufficient onset in #2057 from \(2^{2^{174}}\) to \(2^{2^{170}}\).** For every real \(X\ge 2^{2^{170}}\), the proportion of actual integers in \(X<n\le 2X\) without an A303656 representation is strictly below **224.202354464165 ppm**, using the true integer denominator. This is below #2057’s first whole-window cap of 224.202369437801 ppm. The gain comes from transporting the independently replayed joint refund through the finite positive-threshold argument. I kept the original mixed-conductor tail, lattice errors, and physical head slope. [#2057](https://github.com/Samsen879/a303656/pull/2057)

### Why the adaptive partition transfers at finite \(X\)

The key is to apply the joint refund **before** the shifted Cantelli step. A refund certified at each frozen physical seed lowers the inverse-moment upper budget \(a\) for that seed. The resulting zero-threshold envelope \(Q_0(m,a)\) is increasing in \(a\). The bound on \(\partial_z Q_z(m,a)\) in #2057 only uses \(a\le a_{\max}\) and depends on the unchanged seed mass and phase. Thus the same physical slope applies with the lower intercept. Subtracting a global scalar from the old positive-threshold estimate would not establish this step. [Staged low-head proof](https://github.com/Samsen879/a303656/pull/2057/files)

The reference modulus is still \(q=\operatorname{lcm}(1,\ldots,z)\). It already contains 43 and 127 and all other rows used by the seed certificate. Each adaptive partition is deterministic given the frozen seed, and every leaf depends on coordinates already in \(q\). The joint conditional mean uses the actual shared exponent cycles. Consequently, the head bound transfers to the same finite periodic Gaussian profile \(H\), with no enlarged modulus or separate equidistribution estimate for the leaves. The independent replay gives the whole-window head numerator `155939673538953189365634` over `695533608 × 10^18`, strictly below \(B=224201493278458/10^{18}\). [Independent joint replay](https://github.com/Samsen879/a303656/pull/2057/files)

The finite score error is paid on the **same** soft test and literal endpoints as in #2057. With the actual inner-rectangle Gaussian average \(Y\) and \(g=(1-H/t)_+\), use
\[
\mathbf1_{\{Y=0\}}\le g^2+\frac{(Y-H)^2}{t^2}-\frac{2g(Y-H)}t.
\]
The true exception set is contained in \(\{Y=0\}\). The periodic head estimate gives \(\mathbb E g^2\le B+At/3\). For the signed physical mixed term, #2057 compares \(A_X(Yg)\) with \(\langle J,g\rangle_q\), where \(J\) uses the actual finite label multiset, and pays \(|\langle J-H,g\rangle_q|\le \|g\|_q\sqrt{\Phi}\). The lattice estimate applies directly to \(g\) as a single bounded target function. In particular, the transfer does not sum an endpoint error over the adaptive leaves. [Staged finite-window proof, §§2–6](https://github.com/Samsen879/a303656/pull/2057/files)

### Exact stopping gate

Take \(s=170\), \(z=21\cdot2^{164}\), \(t=23/2^{30}\), and \(C_{\rm sp}\le23/2\). The pinned verifier gives the following ceilings in probability units \(10^{-18}\).

| Term | Ticks |
|---|---:|
| Head slope \(At/3\) | 578,168,121 |
| Actual second-moment error divided by \(t^2\) | 283,017,582 |
| Signed mixed-term payment | 3 |
| **Ceiling after adding the exact rational terms** | **861,185,705** |
| Final window normalization and discrepancy allowance | 2 |

The budget to beat #2057’s first cap is `876159341` ticks before the last two ticks. The resulting strict cap leaves `14973636` ticks to spare. These gates hold at the onset and the finite error terms used in the gate decrease for all larger real \(X\). [Pinned finite verifier](https://github.com/Samsen879/a303656/pull/2057/files)

There is also a precise stopping point for this calculation. At \(s=169\), with the new joint intercept and the same target cap, the verifier’s relaxed lower bound for the **sixth power of the required-to-allowed payment ratio** is greater than `1.736354985`. It already drops the positive endpoint, finite-box and signed-test costs. This rules out closing \(s=169\) by retuning \(z,t\) inside the displayed conservative tail, Euler and modulus-size budgets. It gives no lower bound on the true exception proportion.


### Replay

`python3 -I -B verify.py` recomputes the finite gate from the analytic constants pinned in #2057 and the independently verified integer head from #2060, without executing either prior verifier. See the proof of the finite signed transfer and primitive lattice comparison in #2057, and the exact physical joint-head replay in #2060. The exponent-169 obstruction concerns only this explicit conservative recipe; it is not an arithmetic impossibility. The onset still is an extremely large number.
