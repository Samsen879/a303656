Both strict scalers passed at the fixed onset **\(X\ge 2^{79\,000\,000}\)**. For every real \(X\) in that half-line, the A303656 exception fraction in \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Scaler | Ceiling | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **57.7833367327244328%** | `577833367327244328` |
| Safe moment | **57.7943593787326107%** | `577943593787326107` |

The physical ceiling improves by **8.7872 percentage points** over the rank repricing candidate. The replay uses full \(Q,Q_I\), the full weighted Gaussian-square transfer, and the complete tail `375913635795596043` at scale \(10^{-24}\).

### Accounting against the original cumulatives

In a frozen rank group, let \(F_K\) be the running maximum of the certified lower cumulative mass, \(m_K=F_K-F_{K-1}\), and \(x_K=KZ/s\) the period ceiling. For any nonnegative decreasing rebate \(g\), summation by parts gives an actual rebate of at least \(\sum_K m_Kg(x_K)\). This uses cumulative domination and retains the terminal term.

For an axis with onset lower length \(A\), the baseline charge per unit mass is \(1/A\). The old linear ledger deducts \(1/A-x_K/(4A^2)\). If this expression becomes negative, its positive part still certifies the weaker original deduction. The conditional-cap ledger uses the same baseline and deducts \(1/A-U_\tau(x_K,A)\). Subtracting the two ledger expressions gives exactly \(\sum_K m_K[x_K/(4A^2)-U_\tau(x_K,A)]\). The resulting charge contains one rebate per increment. The same identity holds with the frozen mod-8 weight \(1/2+2^{-50}\). These increments are supported on \(d>Z\), disjoint from the short-conductor rebates. (see the pinned predecessor) · (see the pinned predecessor)

### A coupled convolution cap with paid overlap

For two first-cycle prefixes of lengths \(\ell_1\ge\ell_2\), let \(U\) be their convolution and \(V\) the full cyclic convolution. Write \(s=\ell_1/k_1\), \(t=\ell_2/k_2\), and \(r=\ell_1/\ell_2\). Pointwise \(V\ge st\,U\), so the negative cross term in the square gives
\[
\|U-V\|_2^2\le (1-2st)\|U\|_2^2+\|V\|_2^2.
\]
For \(2st\le1\), put \(m=\min(s,rt)=\ell_1/\max(k_1,k_2)\). Young’s inequality gives \(\ell_1\|U-V\|_2^2\le1+m-2st\). Since \(st\ge m^2/r\), this is at most \(1+r/8\). For \(2st\ge1\), the bound is at most \(1/\ell_1\) before multiplying by \(\ell_1\).

If an axis completes a cycle, its cyclic squared discrepancy is at most \(7/(40\ell_i)\). The frozen coefficient-one convolution inequality then applies. The padded convolution is a convex combination of the two-axis cyclic convolution, the two one-axis convolutions, and the full convolution. These bounds give a common squared cap on the padded row,
\[
C=\frac1{A_5-11}+\frac7{40(A_3-16)}.
\]
Here \(A_3,A_5\) are the fixed directed onset lengths. The separate transient payments still apply. (see the pinned predecessor)

Apply \(C\) to \(d>Z\) with \(8\nmid d\). Write \(c_b=1/A_b\), let \(E_b\) be the actual padded axis discrepancy, and set \(R_b=c_b-E_b\ge0\) and \(\Delta=c_3+c_5-C>0\). The joint cap and the coefficient-one bound together give
\[
D_{\rm conv}\le C-(R_3+R_5-\Delta)_+.
\]
The inequality
\[
(R_3+R_5-\Delta)_+
\ \ge\ (R_3-\Delta)_+ +(R_5-\Delta)_+
\]
allows both original marginals to be used without a joint rank law. Price each marginal with \((c_b-U_\tau(x,A_b)-\Delta)_+\). Relative to the repriced ledger, the baseline gains \(\Delta\) on every unit of actual mass in this class, and each old marginal increment gives back exactly \(m_K\min(\Delta,c_b-U_\tau)\).

A literal retained conductor shows why splitting the threshold into \(\Delta/2\) on each marginal is unsafe. For \(d=3^{16}\cdot67108837\mid q_Z\), the actual periods are \(33554418\) and \(320979482214084\), with preperiods 16 and zero. At the original literal lengths, \(R_3>\Delta/2>R_5\). The split-threshold sum exceeds the available joint credit by more than \(8345678551/10^{18}\). This is a counterexample to the accounting inequality at an actual retained conductor.

### Exact payment and replay

The high reciprocal mass in this class has a lower bound from the **literal** \(q_Z\):
\[
2\prod_{\substack{3\le p\le Z\\p\ \mathrm{prime}}}
      \sum_{j=0}^{\lfloor\log_pZ\rfloor}p^{-j}
-\sum_{\substack{n\le Z\\n\text{ odd}}}\frac1n
-\sum_{\substack{n\le Z/4\\n\text{ odd}}}\frac1n.
\]
The two terms of the product correspond to odd conductors and conductors with 2-adic valuation exactly two. Directed arithmetic gives a mass above `13.498440271`. Inside \(\Phi\), the baseline saving and marginal repayment have floors `451479697471` and `150669196976` at scale \(10^{-18}\). Rounding their **difference once** certifies the deduction `300810500494`. The resulting raw sum is `573514406411769030`, and its signed mixed charge is `3868747583488028`.
