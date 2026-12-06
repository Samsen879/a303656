# A payment obstruction at s=65, even with the exact LCM overlap

**Exact LCM overlap alone cannot bring the current P1 certificate to \(s=65\).** Even with the literal size of \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\) supplied exactly, the existing shifted \(7/9\) envelope and signed-band allocation charge more than **899,169,564 ticks**. Matching the verified \(s=66\) cap allows **755,123,149 ticks**. This leaves a deficit of more than **144,046,415 ticks** after dropping every retained-prime-power charge, the diagonal integral, and the other positive payments.

This is a lower bound on the **certificate’s payment**, under its separate raw and signed accounting. The actual exception count and the sign of the actual covariance remain open.

### Why the obstruction survives exact overlap

At \(X_0=2^{2^{65}}\), set \(M=(693148/10^6)2^{64}>\tfrac12\log X_0\). I use only the literal size requirement \(\log Q\le\tfrac12\log X_0\), with P1’s order-cutoff hypotheses and \(\log Z\ge40\). Divisibility gives
\[
\log L_3(H_3),\ \log L_5(H_5),\ \log q_Z\le M.
\]
These are three separate inequalities. In particular, there is no additive size charge for overlapping reservoirs. The lower bounds on \(\log L_j(H_j)\) give \(B_jH_j^2\le M\). Also \(E=.9999Z\le\log q_Z\le M\) by the ordinary prime envelope. With \(q=Et\), the P1 quantiles consequently satisfy
\[
m(q)^2\le x(t):=\frac{M(1+t)}{.3339},\qquad
h(q)^2\le\max\left\{x(t),\left(\frac{Mt}{3.91}\right)^{4/3}\right\}.
\]
Thus the ninth power of the non-diagonal amplitude being charged is at least
\[
\frac{(12/5)^9}{x(t)^3\max\{x(t)^3,(Mt/3.91)^4\}}.
\]
Integrating a directed lower bound over \(2^{-14}\le t\le2^{12}\) gives **467,043,004** weighted raw ticks. This bound holds uniformly even if an oracle supplies the exact overlap of all three reservoirs. [P1 shifted integral](https://chatgpt.com/c/6b0eeada-1ff8-83e8-967f-6360c4b1324f?messageId=42b8b29b-6af6-5176-a80e-05528004572e), [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

For the signed term, I used all 41,071 inert primes in the initial row through \(2^{20}\), then constructed a feasible energy vector for the existing tail constraints. The first eight bands share their released energy in proportion to the lower discrepancy coefficients. The later bands use their own released energies, including the terminal band. The replay checks every tail inequality exactly. Any bound based solely on those band caps must cover this vector, which costs **395,915,238** ticks. The high finite-prefix term, its raw cross term, and the rough term add another **36,211,321** ticks before the final rounding. [Frozen signed allocation](https://github.com/Samsen879/a303656/pull/2219), [Three-halves band interface](/workspace/shared/a303656_web5/P1/evidence/A303656_round5_P1/proofs/THREE_HALVES_BAND_INTERFACE.md)

With that signed accounting and the existing bridge, a necessary target for any replacement weighted omitted-tail charge is **below 326,913,637 ticks**. The current non-diagonal envelope alone exceeds **467,043,004**, even under the literal size test. A new tail bound or additional signed information is therefore necessary. Both physical endpoints \(X-t\) and \(2X-t\), and the denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), stay in the comparison.


Use `python3 -I -B verify.py`. The rational outward comparison and explicitly feasible band vector were replayed. This is a lower bound on the charges of the stated certificate recipe, not on the actual error. In particular it does not rule out another joint raw/signed inequality, a different envelope, or the s=65 statement. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Related pointwise diagnostic with a different purpose: #2344.
