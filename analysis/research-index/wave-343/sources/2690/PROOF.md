Both strict scalers passed at the fixed onset **\(X\ge 2^{79\,000\,000}\)**. For every real \(X\) in that half-line, the A303656 exception fraction in \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Scaler | Ceiling | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **66.5705516773840341%** | `665705516773840341` |
| Safe moment | **66.5815743233922120%** | `665815743233922120` |

The physical ceiling drops by **27.2461 percentage points** at the same onset. The dominant prefix row fell from `790923670441019985` to `519242850232999418`. The replay uses the full weighted Gaussian-square transfer, full \(Q,Q_I\), complete tail `375913635795596043` at scale \(10^{-24}\), and the literal labels at both physical endpoints.

### Repricing the certified rank masses

Let an axis have literal length \(L\ge A\), transient length \(e\le\tau<A\), and cyclic period \(k\le x\). Pad the cyclic segment of length \(\ell=L-e\) with its uniform orbit law. If \(r=\ell\bmod k\), the padded squared discrepancy is exactly \(r(k-r)/(kL^2)\). It satisfies the uniform bound
\[
U_\tau(x,A)=
\min\left\{\frac{x}{4A^2},\ 
\max\left[
 \left(\frac1A-\frac{(1-\tau/A)^2}{x}\right)_+,\,
 \frac7{40A}
\right]\right\}.
\]

On the first cycle, the exact expression is \(\ell/L^2-\ell^2/(kL^2)\). The negative term comes from centering on the full orbit, and retaining it gives the first entry in the maximum. After a complete cycle, writing \(\ell=(m+u)k\) gives \(\ell D_{\rm cyc}=u(1-u)/(m+u)\le7/40\), since \(m\ge1\) and \(40u^2-33u+7>0\). Padding then gives at most \(7/(40L)\). The bound \(x/(4A^2)\) follows directly from \(r(k-r)\le k^2/4\).

For each frozen rank group, let \(m_K\) be the positive increments of its directed cumulative mass and \(x_K=KZ/s\) its period ceilings. The function \(1/A-U_\tau(x,A)\) is nonnegative and decreasing in \(x\), so Abel summation prices these lower masses directly. The new deduction from the existing \(\Phi\) is
\[
 2\sum_K w_K m_K\left[\frac{x_K}{4A^2}-U_{\tau_K}(x_K,A)\right],
\]
summed over both axes and all rank groups. Here \(w_K=1/2+2^{-50}\) for the \(8\mid d\) class and \(1\) otherwise. The extracted rank groups all have \(d>Z\), so the prior short-conductor deduction is disjoint. Freezing \(A\) at its directed onset value makes this pricing valid for every later literal length. (see the pinned rank-source replay) · (see the pinned rank-source replay)

The replay recovered **8,328 base-3** and **7,805 base-5** positive rank increments. At scale \(10^{-18}\) inside \(\Phi\), capping the linear charge by \(1/A\) saves `897124164086`, and retaining the first-cycle centering term with the completed-cycle bound saves a further `36032180710`. The combined directed deduction is `933156344796`. The revised raw sum is `661101630061459627`, which gives a mixed approximation charge of `4153673380393445` ticks.

Two native controls show why the price depends on the period and transient. At the literal base-5 length \(L=33683213\), take \(p=67108837\), for which \(\operatorname{ord}_p5=p-1\).

- For \(d=4p\mid q_Z\), the actual first-cycle discrepancy exceeds \(499/500\) of the frozen linear charge \(Z/(4A_5^2)\). This rules out even a uniform \(0.2\%\) discount on that linear charge across the rank class.
- For \(d=5p\mid q_Z\), the preperiod is one. With the exact lower length \(A=L\) and period ceiling \(x=k=p-1\), the padded discrepancy exceeds the candidate obtained by using the zero-transient first-cycle formula. The exact excess is \(85863/25379640997306219222828\).

### Accounting against the original cumulatives

In a frozen rank group, let \(F_K\) be the running maximum of the certified lower cumulative mass, \(m_K=F_K-F_{K-1}\), and \(x_K=KZ/s\) the period ceiling. For any nonnegative decreasing rebate \(g\), summation by parts gives an actual rebate of at least \(\sum_K m_Kg(x_K)\). This uses cumulative domination and retains the terminal term.

For an axis with onset lower length \(A\), the baseline charge per unit mass is \(1/A\). The old linear ledger deducts \(1/A-x_K/(4A^2)\). If this expression becomes negative, its positive part still certifies the weaker original deduction. The conditional-cap ledger uses the same baseline and deducts \(1/A-U_\tau(x_K,A)\). Subtracting the two ledger expressions gives exactly \(\sum_K m_K[x_K/(4A^2)-U_\tau(x_K,A)]\). The resulting charge contains one rebate per increment. The same identity holds with the frozen mod-8 weight \(1/2+2^{-50}\). These increments are supported on \(d>Z\), disjoint from the short-conductor rebates. (see the pinned rank-source replay) · (see the pinned rank-source replay)
