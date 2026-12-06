# Optimal physical recentering for a fixed soft-square profile

For every nonempty original integer window, assume the original adaptive a>0 and lower profile ζ are D-periodic, with D dividing Q and H_Q≥ζ. The conditional expectations below use actual class counts, not Haar counts.

### Exact inequality on the integer window

Use the original half-open window \(I_X=(X,2X]\cap\mathbb Z\) and normalized counting measure on its \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\) integers. Let \(Y_X\) be the original finite Gaussian representation statistic, \(H_Q\ge\zeta\) the frozen profile and its lower bound, and \(a=1/T\) the original adaptive weight. Put \(D=Q_I\). Write \(P_D^X\) for the **physical** conditional average on a residue class modulo \(D\), using the actual number of integers in that class. Define
\[
R=Y_X-H_Q,\qquad d=P_D^X R,\qquad x=1-a\zeta,\qquad V=ad,\qquad g=x_+.
\]

For every \(D\)-periodic \(u\ge x\), the pointwise inequality \(\mathbf1_{\{Y_X=0\}}\le(u-aR)^2\) holds. Orthogonality on the actual residue classes gives
\[
\mathbb E_X(u-aR)^2
=\mathbb E_X a^2(R-d)^2+\mathbb E_X(u-V)^2.
\]
The exact minimizing choice in this class is \(u_*=\max(x,V)\). Relative to the original \(u=g\), its refund is
\[
\mathcal R_X
=\mathbb E_X\!\left[(x_+-V)^2-(x-V)_+^2\right],
\qquad
\mathbb E_X[\mathbf1_{\{\zeta\ge T\}}(V_+)^2]
\le \mathcal R_X\le \mathbb E_X V^2.
\]
The inequalities follow pointwise by splitting at \(x=0\). The lower bound pays actual positive prefix discrepancy on inactive hinge cells. [Frozen soft-square and signed projection](https://github.com/Samsen879/a303656/pull/2219)



For any D-periodic estimated center W, the computable choice max(x,W) has loss at most E_X|W−V|² relative to the optimum, by the scalar projection inequality. This states the exact quadratic loss without asserting a case-specific bound on W−V.

### Exact limit of this route

Since \(D\mid Q\) and \(a\) is measurable on the same lower cells,
\[
\mathcal R_X\le\|aP_D^X R\|_X^2\le\|aP_Q^X R\|_X^2.
\]
The off-\(Q\) square \(\|a(Y_X-P_Q^XY_X)\|_X^2\) is the same for **every** score \(u\) in this class. Even the oracle optimizer leaves a nonnegative prefix charge after the refund. So recentering with the fixed \(\zeta\) can improve an actual finite score, but it cannot use that refund to pay the omitted-conductor raw charge or replace the existing signed bound. An improved lower profile on the affected cells, or new information on the signed covariance itself, would go beyond this obstruction.

### Native exact control

At \(X=1801/3\), \(Q=24\), \(D=8\), with the original \(0.99\) label cutoff, there are 20 labels including both copies of \(28\). Using \(a=1\) and the genuine lower profile \(\zeta(r)=\min_{n\equiv r\bmod 8}H_{24}(n)\), the physical refund is strictly between \(0.00027203\) and \(0.00027255\). It occurs exactly in residues \(3,7\bmod8\), while the Haar refund is \(1/3600\). This checks strict refund and zero refund on the same native window. It does not estimate the frozen \(s=65\) refund.


Run `python3 -I -B verify.py` for the original exact finite control and independent scalar projection checks. This is not an improvement of the verified onset s=66. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Related scoped obstruction: #2350.
