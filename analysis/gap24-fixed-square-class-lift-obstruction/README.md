# Fixed square-class scaling cannot lift the native folded Gap-24 pair

**The certified pair cannot be lifted to arbitrarily large common windows by fixed square-class scaling.** This holds even if the two rows use independent multipliers. A single row can be lifted while preserving the tested native geometric inequalities and congruences, so the obstruction is the simultaneous physical window, before the folded lag or uniqueness tests.

### Exact scaling boundary

Fix two seed norms \(M_i\) and fixed positive integers \(a_i,b_i\). Allow independent lifts
\[
x_i=a_iM_i k_i^2,\qquad x_i+24=b_i(M_i+24)l_i^2.
\]
The result also holds for a fixed finite menu of \(a_i,b_i\). Put \(D_i=a_ib_iM_i(M_i+24)\). Then
\[
(x_i+12)^2-D_i(k_i l_i)^2=144.
\]
If \(D_i\) is square, factoring gives finitely many possibilities. Otherwise
\[
\gamma_i=x_i+12+k_i l_i\sqrt{D_i}
\]
has norm \(144\) in a fixed real quadratic field. It lies in one of finitely many orbits \(\alpha_i\epsilon_i^{e_i}\), where \(\epsilon_i>1\) is a fixed positive Pell unit of norm one. To see finiteness, multiply by a unit power to put the first embedding in \([1,\epsilon_i)\). The other embedding is \(144/\alpha_i\), so the integer coefficients of the resulting element are bounded.

If two **distinct** lifted norms lie in one original window \((Z,Z+CX^{2/3}]\), \(Z\in[X/3,X]\), then
\[
0<\left|\frac{\gamma_1}{\gamma_2}-1\right|\ll_C X^{-1/3}.
\]
Here \(e_i=O(\log X)\). Matveev’s bound applied to the fixed algebraic numbers \(\alpha_1/\alpha_2,\epsilon_1,\epsilon_2\) gives a lower bound \((\log X)^{-O(1)}\) for the same nonzero quantity. It exceeds the required window tolerance for all sufficiently large \(X\). This is an effective eventual obstruction, with constants depending on the fixed square classes. [Matveev’s original theorem](https://doi.org/10.1070/IM2000v064n06ABEH000314) · [Positive-real product form, Theorem 2.1](https://doi.org/10.1016/j.jnt.2020.05.005)

For the two certified seeds, a **shared** first-norm multiplier is ruled out much earlier by elementary arithmetic. With \(H=100X^{2/3}\), the window condition implies
\[
X\le \left(\frac{300M_1}{M_1-M_0}\right)^3,
\qquad M_1>M_0.
\]
The floor of this bound is \(80569548052079227\). A dyad containing even one split prime with \(b<1/87\) requires \(X>(5/2)^{87}\). Thus the common-multiplier lift cannot reach the admissible dyad at any scale for this \(H\).

### What single-row lifting preserves

For one seed \(M\), Pell units for \(D=M(M+24)\) act on \((k,l)\) by the integral determinant-one matrix
\[
\begin{pmatrix}u&(M+24)v\\ Mv&u\end{pmatrix},
\qquad u^2-Dv^2=1.
\]
A positive power is the identity modulo \(4320\), giving arbitrarily large positive solutions from \((1,1)\) with the original congruences. Scaling the two Gaussian vectors separately by \(k,l\) preserves the literal gap \(24\). The replay verifies that the two seed rows' high-top, wedge, and canonical-origin inequalities persist throughout the exact range \(1-24/M\le l/k\le1\).

There is also a label-recovery boundary. Multiplying by an integer \(k\) inherits **all** Gaussian representations of \(Mk^2\) from \(M\) exactly when \(k\) has no split-prime factor, by the sum-of-two-squares representation formula. Such scaling on both norms introduces no fresh split anchor. A fresh split anchor dividing a multiplier adds at least a factor of three to the raw representation count. The original exhaustive label list then requires a new recovery argument.

These results rule out fixed square-class scaling as a route from the small control to an asymptotic folded contributor. They leave changing square classes and other native constructions open.

## Offline replay

Stage the exact immutable sources listed in `INPUTS.txt`, preserving their listed paths. From that directory run `python3 -I -B /path/to/replay.py`. The offline exact arithmetic verifies the separate-row controls and the elementary shared-scale cutoff; the independent-scale eventual result additionally uses the stated real logarithm theorem.
