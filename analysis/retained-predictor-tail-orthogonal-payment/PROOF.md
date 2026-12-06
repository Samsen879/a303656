The all-history pairing for the previously pinned gate \(81\,944\,351\) is below **\(2.0\times10^{-8}\)**. A single orthogonal norm payment bounds the last five retained gates together by **\(3.2\times10^{-8}\)**. The existing \(1/9500\) residual allowance can also cover those five predictors **and every retained fresh gate with joint axis-order maximum at least \(2^{29}\)**, using one combined charge before the signed ledger’s factor of two.

These bounds hold on the frozen interval \(2^{290\,000\,000}\le X\le2^{293\,000\,000}\). They cover all low histories with their original weights.

### One payment across histories and gates

For a gate \(p_j\), write \(D_j=\Delta_jV\), \(V=ab(J-H)\), and let \(c_j\) be the product of \(1-1/r\) over its future gates. Fix the past history. If \(B\) is its surviving label mass, the actual future scalar satisfies \(S\le B\) and \(\mathbb E S=c_jB\). These identities use independent **target coordinates** and retain the shared exponent labels. An exact variance is available from the ordered-label pair kernel.

The predictor keeps \(S\) inside the hinge and replaces the future-dependent anchor mass by its conditional mean \(a_j\). Centering and the Lipschitz bound give \(\|U_j\|_{2,p_j}\le\gamma\|a_j\|_{2,p_j}\). Thus, for a gate set \(\mathcal B\), one Cauchy–Schwarz inequality on the direct sum gives
\[
\left|\sum_{j\in\mathcal B}\langle D_j,U_j\rangle_Q\right|
\le \sqrt{R\sum_{j\in\mathcal B}\mathbb E_Q\|U_j\|_{2,p_j}^2},
\qquad R=204/1000.
\]
Here \(\sum_j\|D_j\|_Q^2\le\|V\|_Q^2<R\) by martingale orthogonality. The raw norm enters once. [Frozen raw-square receipt](<pinned/SIGNED_BONFERRONI_CAP.md>)

The finite-knot bound also has a joint version. For the signed scalar curve \(F_j\), its Lipschitz constant is at most \(\gamma\|D_j\|_{2,p_j}/2\), by subtracting the midpoint of the score change before pairing with centered \(D_j\). On any certified support interval \([L,B]\), the endpoint chord and curvature correction from the preceding result therefore satisfy
\[
C_j(m)+\Lambda_jD
\le F_j(B)+3L_{F_j}B(1-c_j).
\]
The proof uses \(D\le(B-L)B(1-c_j)\) and \(\Lambda_j\le2L_{F_j}/(B-L)\). An affine majorant through \(F_j(B)\), with slope determined by the largest signed secant to a knot or endpoint, replaces the factor \(3\) by \(1\). Both bounds keep the same true future scalar. Because \(B\le1\), the same direct-sum payment applies with per-gate norm bounds
\[
\sqrt{\mathbb E\gamma^2\|a_j\|_{2,p_j}^2}
    +\frac{15}{7}(1-c_j)
\]
for the quadratic knot bound, or with \(5/7\) for the affine majorant.

### Five actual retained gates

Use this order for the final five gates. The order certificates verify their retention in the original reservoirs. The \(24461\) row is protected by its prime cutoff. [Retained modulus proof](<pinned/EXTRA_BASE3_BAND.md>)

| Gate | \(\operatorname{ord}_p9\) | \(\operatorname{ord}_p(5^{18})\) |
|---:|---:|---:|
| 151631087 | 23789 | 75815543 |
| 326751167 | 23743 | 163375583 |
| 517342451 | 23677 | 258671225 |
| 81944351 | 24461 | 40972175 |
| 78939491 | 2135 | 56791 |

For a general gate, the frozen posterior domination gives
\(\mathbb E\gamma^2\|a_j\|_{2,p_j}^2\le c_j^2 e_j/p_j\), with \(e_j=300/(49k_j)\) and \(k_j\) the larger axis order. The last gate admits a materially smaller \(e_j\).

At \(q=78\,939\,491\), the two phase subgroups have sizes \(a=2135\) and \(b=56791\). All phase cosets are the subgroups themselves because the orders are unchanged by the phase powers. Their intersection has size \(g=427\). Enumerate one representative from each intersection coset on the first axis, paired with every element of the second. Raising each nonzero sum to the \(g\)-th power identifies its intersection coset. Each orbit counted in a tag supplies exactly one pair at every target in that tag. The exact additive fibre maximum is **10**.

The full histogram improves on the maximum. If \(\mu_t\) is the unmasked atom and \(x_t=\gamma a_{j,t}/c_j\), then \(x_t\le C_*\mu_t/z\) and \(\sum_t x_t\le10/7\). For a threshold \(u\), bounding \(x_t^2-(C_*u/z)x_t\) by its nonnegative endpoint maximum gives
\[
e_q\le\frac{300}{49}u+\frac{125}{7}
         \sum_t\mu_t(\mu_t-u)_+ .
\]
These two coefficients use the frozen inverse first and second moment bounds, respectively. At \(u=3/(ab)\) the right side is \(1884580/9640175648509\), over 550 times smaller than \(300/(49\cdot56791)\). [Frozen posterior normalization](<pinned/SIGNED_BONFERRONI_TRANSFER.md>) · [Inverse-moment input](<pinned/ADAPTIVE_SOFT_SQUARE_PROOF.md>)

| All-history scope | Actual pairing | Affine majorant | Quadratic knot majorant |
|---|---:|---:|---:|
| Gate \(81\,944\,351\) | \(<20\cdot10^{-9}\) | \(<24\cdot10^{-9}\) | \(<32\cdot10^{-9}\) |
| Final five gates, one payment | \(<32\cdot10^{-9}\) | \(<42\cdot10^{-9}\) | \(<69\cdot10^{-9}\) |

### Combining the predictor and residual once

Place all fresh gates with \(k_p\ge K=2^{29}\) immediately before the final five, and put every unselected gate earlier. This large-order class is nonempty. The retained prime \(17\,189\,128\,703\) has base-3 order \(37\) and \(\operatorname{ord}_p(5^{18})=8\,594\,564\,351\).

Let \(P_{\mathcal B}\) bound the squared predictor payment norm for this tail, using the quadratic knot bounds on the final five. The high-order part costs at most \(300/(49\cdot50K)\), from the fresh reciprocal-mass bound \(1/50\). Let \(E_{\mathcal B}\) bound the residual energy on the same tail. The ordered-pair residual bound charges all pairs with a high-order member at most \(300/(49\cdot2\cdot50^2K)\). The ten pairs within the final five use their exact joint LCMs. [Disjoint residual proof](https://github.com/Samsen879/a303656/pull/2729)

The full residual and these predictor charges together use
\[
\sqrt{R\left(
  \frac{54}{10^9}+P_{\mathcal B}
       +2\sqrt{P_{\mathcal B}E_{\mathcal B}}
\right)}<\frac1{9500}.
\]
The cross term pays the interaction within the **same** increment. Distinct increments are orthogonal. This combined charge replaces the residual-only \(1/9500\) payment. The standalone numbers in the table are comparison bounds.


The remaining centered modular term is precisely the predictor pairing over gates outside this tail. The low-history pairing and inherited physical transfer remain separate. The latter still uses the full \(Q,Q_I\), both shifted endpoints for every literal label, and \(\lfloor2X\rfloor-\lfloor X\rfloor\). No new whole-window cap was evaluated.