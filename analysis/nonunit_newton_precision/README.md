**Nonunit factorials preserve Newton recovery of residue functions and impose an exact loss on coefficient recovery.** In the literal index-1 evaluator, original row 14 has a nonzero coefficient \(4\cdot11^{11}\bmod11^{12}\) on the eleventh falling factorial. Its eleventh Newton difference vanishes mod \(11^{12}\). Raising just the two endpoint evaluations to mod \(11^{13}\) recovers the coefficient.

### Replacement for the unit-factorial condition

After a weighted implicit-jet extraction, fix one output row and one jet slot. Write its remaining outer coefficient as
\[
P(X)=\sum_{\beta}a_\beta X^\beta,\qquad v_p(a_\beta)\ge w\cdot\beta
\]
for positive outer weights \(w\). Let \(E\) be the required precision exponent for this slot, and retain the lower set \(\Lambda_E=\{\beta:w\cdot\beta<E\}\). Write
\[
P(X)=\sum_\alpha c_\alpha (X)_{\underline{\alpha}},
\qquad
(X)_{\underline{\alpha}}=\prod_j\prod_{i=0}^{\alpha_j-1}(X_j-i).
\]
The monomial-to-falling-factorial change of basis is integral, invertible and triangular on a lower set. It preserves the bound \(v_p(c_\alpha)\ge w\cdot\alpha\), since the coefficient at \(\alpha\) receives contributions only from \(\beta\ge\alpha\).

Let \(\lambda_\alpha=v_p(\prod_j\alpha_j!)\). The exact difference identity is
\[
D_\alpha=\Delta^\alpha P(0)=\Bigl(\prod_j\alpha_j!\Bigr)c_\alpha.
\]

- **Function recovery.** Node values mod \(p^E\) determine all \(D_\alpha\bmod p^E\) by integer differences. The formula \(P(X)=\sum D_\alpha\prod_j\binom{X_j}{\alpha_j}\) then recovers the residue function on all integer inputs. This uses integer-valued binomial polynomials and requires no division in \(\mathbb Z/p^E\).
- **Exact coefficient ambiguity.** Those same node values determine \(c_\alpha\) only mod \(p^{\max(w\cdot\alpha,E-\lambda_\alpha)}\). The kernel in the coefficient lattice is the direct product of the corresponding coordinate ideals. In particular, its size is
  \[
  p^{\sum_{\alpha\in\Lambda_E}\min(\lambda_\alpha,E-w\cdot\alpha)}.
  \]
  This follows because node-to-difference conversion is unit triangular and the difference map in the falling basis is diagonal.
- **Coefficient recovery.** To recover \(c_\alpha\bmod p^E\), compute \(D_\alpha\bmod p^{E+\lambda_\alpha}\), then divide by the factorial. For its direct difference sum, node \(\gamma\le\alpha\) needs only exponent
  \[
  E+\lambda_\alpha-v_p\binom{\alpha}{\gamma}.
  \]
  Higher-weight terms of the actual analytic graph are harmless here: their Stirling expansion has integral coefficients, so terms discarded at \(p^E\) contribute multiples of \(p^{E+\lambda_\alpha}\) to \(D_\alpha\).

The uniform extra precision \(\lambda_\alpha\) is sharp. The admissible perturbation \(p^{E-1}(X)_{\underline{\alpha}}\) changes a coefficient mod \(p^E\) and vanishes at **every** integer input mod \(p^{E+\lambda_\alpha-1}\). For divided carries, pointwise divisibility by \(p^d\) can be certified in the binomial basis. **Coefficientwise** divisibility requires the stronger tests \(D_\alpha\equiv0\bmod p^{d+\lambda_\alpha}\).

### Literal index-1 boundary check

Use the pinned index-1 seed, twist \(1\), gauge \(x_2=1\), and the verified eighth-layer point from the mixed-jet control. Keep its other free coordinates fixed and set the zero-based free coordinate \(x_{27}=63034+11X\). Solve the original 27 regular equations. For original row 14 the replay obtains:
\[
\Delta^{11}F_{14}(0)=7\cdot11^{12}\bmod11^{13},\qquad
c_{11}=4\cdot11^{11}\bmod11^{12}.
\]
The intermediate binomial multipliers \(\binom{11}{j}\), \(1\le j\le10\), are divisible by 11. Thus only \(X=0,11\) need the extra digit. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

A sharp source-level comparison replaces **only** original row 14 by
\[
F_{14}^{-}=F_{14}-4\prod_{i=0}^{10}(x_{27}-63034-11i).
\]
The regular graph is identical. On \(x_{27}\equiv63034\bmod11\), the two systems have identical residue functions mod \(11^{12}\). Their eleventh falling coefficients are \(4\cdot11^{11}\) and \(0\) at that precision. At the same original graph point with \(X=11\), the rows differ by \(7\cdot11^{12}\bmod11^{13}\). The comparison system is used solely to test recoverability. The replay also checks the genuine original eighth-layer positive and its matched seventh-layer nonlift.


### Replay

Run `python -B index1_nonunit_newton.py`. The synthetic replacement row is solely a coefficient-recovery countercontrol, not a new native lift. The literal original graph boundary and matched finite-layer controls are checked separately.
