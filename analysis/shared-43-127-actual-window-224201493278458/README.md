## Exact joint mod-43/mod-127 refund

The joint mod‑43/mod‑127 refund strictly improves the per-profile mod‑43 certificate at **all 695,533,608 frozen physical winner occurrences**. I replayed all 216 slices with the original winner rule and physical multiplicities. The new strict asymptotic caps are:

| Scope | Per-profile mod‑43 cap | Joint cap |
|---|---:|---:|
| Whole window | 224.201585006408 ppm | **224.201493278458 ppm** |
| Worst fixed slice | 226.886602299471 ppm | **226.886520398753 ppm** |
| Worst even slice | 225.001345387602 ppm | **225.001243810654 ppm** |

The worst slices are still 71 and 179. The global decrease is \(0.000091727950\) ppm. This uses the existing #1529 asymptotic actual-integer zero-event transfer. It supplies no finite \(X_0\) or estimate of the true Boolean covariance.

### Joint refund and why it is safe

For one frozen winning state, let \(W(u)\) count its live second exponents modulo 5 at \(u\bmod315\), and write \(k=\sum_u W(u)\). The two added rows read **the same** \(u\bmod63\) and \(v\bmod7\). The mod‑43 row uses the reduction to \(u\bmod21\). Every surviving \(v\bmod5\) has one lift to each \(v\bmod7\), so the common channel has total count \(n=7k\).

Write \(H_{43}(x)\) and \(H_{127}(y)\) for the hit counts and \(H(x,y)\) for their joint hit count on that channel. I refined the proposed two-bucket test by partitioning the 127 targets according to their occupancy on the unconditioned, phase-specific \(63\times7\) exponent box. For a bucket \(S\) of size \(s\), the exact conditional mean of the normalized seven-row survival \(R\) is
\[
\mu_{x,S}
 =\frac{43\cdot127}{42\cdot126}
 \frac{s(n-H_{43}(x))-\sum_{y\in S}H_{127}(y)
                    +\sum_{y\in S}H(x,y)}{sn}.
\]
The numerator is inclusion–exclusion on the same labels. The other five target factors average to one for each fixed label. Thus the calculation uses independence of the *target CRT coordinates* and preserves the dependence of the two label images.

For an admissible lower support \(\ell\) and upper variance \(V\) of \(R\), put \(b=1+V/(1-\ell)\). The inverse certificate subtracts the convex slack
\[
\psi_{\ell,b}(x)=\frac{(x-\ell)(x-b)_+^2}{\ell b^2x}
\]
from the upper bound \(1+V/(\ell b)\). Indeed, adding the **unclipped** slack to \(1/x\) gives a quadratic with positive quadratic coefficient whose expectation is at most \(1+V/(\ell b)\). The clipped slack is no larger on \(x\ge\ell\). Above \(b\) it has second derivative \(2/(\ell b^2)-2/x^3>0\), and the right derivative at \(b\) is zero. Jensen therefore gives the joint-bucket refund
\[
\frac1{43\cdot127}\sum_x\sum_S |S|\psi_{\ell,b}(\mu_{x,S}).
\]
This is a lower bound for the full joint-channel refund. The replay rounds means down and the slack parameters up. The upward-rounded \(\ell\) is used only in evaluating the slack. The support assertion uses the underlying exact lower support. The replay takes the greater of the single and joint lower refunds and applies **one** deduction from the frozen #1529 score.

For the support and variance calculation, the replay uses actual row peaks and collision energies at 43, 127 and 271, and the original capacity bounds for the other four rows. For any nonempty row subset, the probability that two live labels collide in every row in that subset is at most the smallest of its row collision energies. Expanding the seven independent target averages then gives the variance bound used below. No product of label collision probabilities is used. The original inverse-moment envelope is left unchanged. These support and variance bounds are used only in the convex slack, not as a replacement for the original inverse input.

### Exact receipts

The original physical winner histogram has SHA‑256 `265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0`. At score scale \(10^{-18}\), the single-row refund sum was `307629486708650255`, and the joint refund sum was `371429358573806366`. The additional deduction was `63799871865156111`. The joint refund vector has SHA‑256 `14f6520bfdaa75c7c79b485efb45b1d37d5188edef1c62fc6e1b420c0a8c97f2`.

The exact whole-window numerator is `155939673538953189365634` over `695533608 × 10^18`. The worst-slice numerator is `730588889534767979959` over `3220063 × 10^18`. The worst even numerator is `724518180148663158889` with the same denominator. Each printed cap is strictly above its exact quotient.

I also replayed the literal \(43\times127\) grid at physical target \(566731091\), slice 11, frozen phase \((0,5)\), and \(k=1341\). Using the same \(10^{-12}\) inverse-refund scale, the single, bucketed and full joint refunds were **2,404,036**, **2,813,928**, and **2,834,935**. This independently checks that the bucket contraction preserves the intended signed intersection term. The whole 216-slice result uses the bucketed calculation.


### Independently rebuilt actual-address replay

Run `OPENBLAS_NUM_THREADS=1 python3 -I -B verify.py` from this directory. NumPy is required, but all matrix contractions, caps and aggregate decisions are exact integer or rational operations. `replay.txt` records the resulting strict gaps and vectors. The frozen score input is copied byte-for-byte from #2057, matching #1592 and pinned by SHA-256 in the verifier. The root reconstruction enumerates literal native exponent tags and the physical 7×19×31×11×71 address order. It does not execute downloaded code. The new proof depends on the #1529 selector and prior actual-integer asymptotic transfer; it subsumes and never stacks #2059. This does not alter #2057.
