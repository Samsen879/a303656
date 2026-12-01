**The same whole-window target now holds for every real \(X\ge 2^{141\cdot2^{68}}\)**, with a strict cap of **224.202366964289 ppm**. This lowers the previous certified value of \(\log_2 X\) by **6%**. The new ingredient is an unclipped test whose projection onto a smaller inert panel is exact. The full raw-square budget and both physical endpoints are retained.

At the fixed endpoint \(X=2^{2^{75}}\), the new gate pays **829,877,690 ticks**, down from **862,623,018** at the same \(w=0.1735\). It still exceeds the available budget by **45,446,299 ticks**. This does not certify \(s=75\).

### An exact projection for the signed test

Keep N1’s actual \(Y_X,H_q,\zeta=\lambda\kappa S_Z\), where \(\lambda=(8/225)/c_*\). Write \(s=S_Y\) for the full low-history mass at \(Y=35801\), and retain
\[
T=\max\{t,\lambda\kappa(A_0s+\beta)\},\qquad a=1/T.
\]
Use the **unclipped** \(g=1-\zeta/T\). On \(Y_X=0\) the test is \(g+aH_q=1+(H_q-\zeta)/T\ge1\). Also, the existing head proof already bounds the full quadratic \((1-\zeta/T)^2\) by its conditional first and second moments. The head payment and the bound \(D_{\rm test}\) for \(\|ag\|_2^2\) therefore carry over. [N1 adaptive quadratic test](https://github.com/Samsen879/a303656/pull/2138) (`agent_endpoint/ADAPTIVE_SOFT_SQUARE_PROOF.md` in the attached archive)

Take \(B=2^{34}\). Let \(P_B\) be conditional expectation on mod \(216\) and the inert target primes through \(B\). With \(F=ag\), the genuine survival martingale gives the exact identity
\[
P_BF=a(1-\lambda\kappa S_B/T).
\]
The shared exponent labels remain in \(S_B\) and \(S_Z\). Only the new target residues are averaged.

For a continuation prime \(p\), a single current label value has normalized mass at most \(9/\operatorname{ord}_p(9)\). Indeed, the survivor density relative to the original phase Haar law is at most the inert normalization product, which is below \(9\) in this range. The increment variance given the past is at most \(p/(p-1)^2\) times this peak times the current mass. Using the exact log-LCM order bound and partial summation gives
\[
\mathbb E[(S_Z-S_B)^2\mid\mathcal F_Y]
\le \frac{36s}{\sqrt B\log B}.
\]
Here the log-LCM coefficient is \(9/25\). The replay checks orders \(20,\ldots,31\) directly, and the inherited \(7/20\) bound applies from order 32. Since \(T\ge\lambda\kappa s\), the audited \(\mathbb E[\kappa^{-2}s^{-3}]<31/100\) proves
\[
\|F-P_BF\|_2^2\le
\Psi=\frac{31}{100}\left(\frac{c_*}{8/225}\right)^2
           \frac{36}{\sqrt B\log B}.
\]
[Conditional variance formula](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/PR327_CONDITIONAL_SOURCE.md` in the attached archive) · [Log-LCM input](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

### Spend each signed norm only once

For the literal discrepancy \(D=J-H\), write \(\Phi_I\) for the existing full inert norm bound and \(\Phi_B\) for its smaller-panel counterpart. The exact cyclic remainder gives
\[
\Phi_B\le
\frac{50}{9C}\left(\frac{13}{36C}\right)^{1/10}174
+\frac{80}{27C^2}\,14,\qquad C=\log X.
\]
To see this, retain the per-divisor factor \(\min(1,13d/(36C))\) in the squared prefix error and bound it by \((13d/(36C))^{1/10}\). The tilted divisor mass on the panel is below \(174\), and its ordinary mass is below \(14\). The replay certifies the tilted bound with a finite prime sieve through \(10^6\), then mod-\(4\) partial summation through \(B\). The \(3\)-adic transient remains paid. [N1 inert-prefix norm](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/INERT_SIGNED_PROJECTION.md` in the attached archive)

Orthogonality on the panel and its complement now gives
\[
|\langle F,D\rangle|
\le
\sqrt{(D_{\rm test}-\Psi)\Phi_B}
+\sqrt{\Psi(\Phi_I-\Phi_B)}
\quad\text{if}\quad
\frac{\Psi}{D_{\rm test}}+\frac{\Phi_B}{\Phi_I}\le1.
\]
This follows by maximizing the two-term Cauchy–Schwarz bound under the two total norm bounds and the two indicated component caps. In the stated range the objective increases in each capped component up to its cap. Freezing all four caps at the proposed endpoint makes the comparison uniform on the real half-line.

The endpoint payment accounts for unclipping. In this gate \(|g|\le128\), so the signed lattice error is paid with the extra factor \(128\). The periodic head error is at most \(128^2q/X\) and fits within the existing normalization reserve. The raw-square term is unchanged, and the denominator remains \(\lfloor2X\rfloor-\lfloor X\rfloor\). [Physical lattice transfer](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached archive)

### Exact replay

This uses the previously certified \(W_{\rm low}>31/2\), \(K_{11}<15/2\), and raw-overlap bound. It independently checks the new panel constants and the complete gate. [N1 proof inputs](https://github.com/Samsen879/a303656/pull/2138) (`FINAL_WINDOW_THEOREM.md` in the attached archive)



The smaller panel cuts the signed allowance at the tested \(s=75\) endpoint by about **32.75 million ticks**. It also yields a passing earlier real threshold without any refund from the unresolved conductor sectors. No GitHub changes were made.

Run `python3 verify.py`. The proof inherits the complete-conductor raw overlap and the exact short-mass certificate from [#2186](https://github.com/Samsen879/a303656/pull/2186). The orthogonal budget is maximized over the full admissible component rectangle at the frozen endpoint; it does not assume the component errors achieve their caps simultaneously. This is not s=75 or a pointwise result.
