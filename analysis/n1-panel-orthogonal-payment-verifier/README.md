# Exact verifier for the two-panel gate and rational multiband caps

The extended checker reproduces the [#2193 two-panel gate](https://github.com/Samsen879/a303656/pull/2193) and preserves all six earlier certificates byte-for-byte.

| \(x\) in \(X_0=2^x\) | Total payment ticks | Result against 784,431,391 |
|---|---:|---|
| \(2^{75}\) | 829,877,690 | Fail |
| \(140\cdot2^{68}\) | 785,387,582 | Fail |
| \(141\cdot2^{68}\) | 781,957,879 | Pass |

The passing certificate reproduces the strict cap of **224.202366964289 ppm** for the actual integer window, conditional on the pinned analytic inputs. Its signed payment is **52,145,805 ticks**. The tilted sieve independently gives **927,727,727,689** upper ticks at scale \(10^{-12}\).

Seven new mutations were rejected, including excess capped norm fractions, inward rounding of either signed square root, and replacing the physical endpoint factor \(128\) with \(1\). Both endpoint amounts round to one tick individually, so the checker also verifies the exact rational payment \(768f\epsilon/t\). The analytic survival projection, variance bounds, and physical transfer remain proof inputs.

### Exact multiband arithmetic

The checker also maximizes \(\sum_i\sqrt{x_i y_i}\) for arbitrary rational per-band caps \(a_i,b_i\) and two total budgets. After removing zero-cap bands and trimming each budget to the available cap sum, write \(X,Y\) for the totals. If \(\sum_i\min(a_i,b_iX/Y)\ge X\), a proportional allocation attains the Cauchy–Schwarz bound. Otherwise the optimum is
\[
x_i=\min(a_i,r b_i),\qquad y_i=\min(b_i,s a_i),
\]
where the two clipped sums determine \(r,s\) exactly. Here \(rs>1\). Each ratio \(y_i/x_i\) lies in \([1/r,s]\), with equality at the lower end when \(x_i\) is free and at the upper end when \(y_i\) is free. The supporting AM–GM inequality has constant coefficients on free coordinates. The constant parts cancel by conservation of the two totals, and the excess coefficients multiply only capped coordinates, which cannot increase. This proves optimality using \(O(k\log k)\) rational comparisons.

The three-band control with totals \(10,10\) and caps \((2,4,6),(6,4,2)\) gives exact radicands \((8,16,8)\). The `--bands` CLI accepted the supplied upper roots and rejected a one-unit inward mutation. This certifies the arithmetic for supplied caps. Applying it to further analytic panels requires establishing their caps. The self-test contains the rational fixture.



Run `python3 -I -B -O tailcheck.py --self-test` and `python3 -I -B -O tailcheck.py --verify samples.json`. Source SHA-256 `657c1abd200139bc428a6995ea7a240c5c90135b608b3bf035c9bd1256bb447a`. The original six-gate artifact remains intact in #2200. The analytic bounds are inputs, not formalized by this tool.
