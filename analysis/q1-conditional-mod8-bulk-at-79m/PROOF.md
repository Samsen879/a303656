Both strict scalers passed at the fixed onset **\(X\ge 2^{79\,000\,000}\)**. For every real \(X\) in that half-line, the A303656 exception fraction in \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Scaler | Ceiling | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **53.4068352042085318%** | `534068352042085318` |
| Safe moment | **53.4178578502167097%** | `534178578502167097` |

The physical ceiling improves by **2.7597 percentage points**. The new bound applies the coupled convolution estimate to the full high-conductor class \(8\mid d\). The replay uses complete \(Q,Q_I\), the literal label multiset, and complete tail `375913635795596043` at scale \(10^{-24}\).

### Conditional convolution at \(8\mid d\)

The base-3 phases \(\{1,3\}\) and base-5 phases \(\{1,5\}\) give four distinct sum residues modulo 8. Thus the four conditional convolution differences have disjoint supports in the **full** modulus \(d\).

For an axis of length \(L\) and transient \(e\), let \(n_i\) be the number of cyclic entries in phase \(i\). After the original uniform padding, the phase weight is \(p_i=(n_i+e/2)/L\). Its conditional law is a convex combination of the literal phase prefix and the full conditional orbit law. The phase prefix is a prefix of the every-other-entry cycle on \(d\). Since \(n_i\ge (L-e-1)/2\), the two onset lower lengths for these prefixes are
\[
h_3=(A_3-17)/2,\qquad h_5=(A_5-12)/2.
\]
The previous two-axis bound therefore gives \(C_{\rm ph}=1/h_5+7/(40h_3)\) in every conditional cell. The padded conditional mixtures satisfy the same bound by convexity.

Write \(B_8\) for the squared norm of the within-cell convolution difference, with its actual phase weights. Disjointness gives a sum of cell squares, and \(\sum_i p_i^2\le 1/2+1/(2L^2)\). Consequently
\[
B_8\le C_8=
\left(\frac12+\frac1{2A_3^2}\right)
\left(\frac12+\frac1{2A_5^2}\right)C_{\rm ph}.
\]
The original phase-rounding payment still applies. An exact check at \(d=840\) with literal lengths \(8,10\) and transients \(1,1\) gives phase weights \((7/16,9/16)\) and \((9/20,11/20)\). The product of their squared masses is \(1313/5120>1/4\), and the inner product of the within-cell and phase-rounding differences is \(7/230400>0\). Both effects are accounted for in the bound. (see the pinned predecessor)

### Payment for the full class

The earlier bound on this same within-cell square is \(\beta(E_3+E_5)\), with \(\beta=1/2+2^{-50}\) and \(E_b\) the padded marginal discrepancies. Let \(R_b=1/A_b-E_b\) and set
\[
\Delta_8=1/A_3+1/A_5-C_8/\beta>0.
\]
Combining the two bounds gives \(B_8\le C_8-\beta(R_3+R_5-\Delta_8)_+\). The new baseline saves \(\beta\Delta_8\) on each unit of high reciprocal mass with \(8\mid d\). The two old marginal rebates give back \(\beta\min(R_b,\Delta_8)\) on their certified increments. The paired rank count then prices the additional joint credit \(G_{\Delta_8}\) on the same conductor, using the exact decomposition from the preceding ledger.

The literal \(q_Z\) supplies the lower mass
\[
(1-2^{-24})\prod_{\substack{3\le p\le Z\\p\ {\rm prime}}}
\sum_{i=0}^{\lfloor\log_p Z\rfloor}p^{-i}
-\tfrac12 H_{Z/8}>7.788940050.
\]
For the paired count, the reciprocal weight of \(d=8m\) is \(1/(2m)\). This gives the directed harmonic error \(4/Z\) per panel-divisibility term. The first omitted 2-power is \(2Z\), and its multiples are deducted in their actual joint class. The paired prices vanish in every class at \(K=128\). (see the pinned predecessor)

At scale \(10^{-18}\) **inside \(\Phi\)**, the baseline saving, marginal repayment, and paired credit have floors `130257571477`, `61469110786`, and `25657064343`. Taking the floor of the net amount once gives **`94445525034`**. The strict scalers returned prefix row `388040626327289772`, raw sum `529899406155749981`, and mixed charge `3718732554348068`. The onset lengths and all refunds are frozen for the real half-line. Each integer label occurrence retains its endpoints \(X-\sigma,2X-\sigma\), whose floor difference is the original integer denominator.
