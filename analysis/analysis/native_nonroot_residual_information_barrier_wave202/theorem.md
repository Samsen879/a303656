**The \(43\)-root budget does not decide the sign on the \(42/43\) nonroot targets.** I re-derived the \(\pi/2\) upper coefficient on those targets, with exact valuation gates and both physical endpoints. I also obtained a sign obstruction: two Boolean arrays on the literal native labels and targets match every fixed-panel first-moment profile, obey all valuation gates in a panel tending to infinity, and satisfy the \(\pi/2\) bound for every distinct pair. Their limiting nonroot residuals are \(+\tfrac9{16}H_\times\) and \(-\tfrac9{16}H_\times\), where \(H_\times\) is the actual normalized all-inert projected product. These arrays test what the available estimates imply. The true two-square residual remains open.

## The nonroot coefficient and the valuation audit

Let \(C^\times\) be the original short-window cell \(n\equiv r\bmod216,\ n\equiv341\bmod343\), \(r=71,179\), with \(n\equiv14\bmod43\) removed. Keep the two native selected label rectangles. Write
\[
 H_\times=1+G_\times,\qquad
 R_\times=\frac{\mathbb E_{C^\times}UV}{\mu_U\mu_V}-H_\times,
\]
where \(U,V\) are the true Boolean counts and \(H_\times\) denotes the projected product in the fixed-panel iterated limit. If the true mixed moment has no limit, the bounds below apply to its liminf and limsup. The preceding selector certificate gives \(H_\times>1.024035\).

For a label pair \(s,t\), use the literal quotient \(m=(n-s)/49\), the shift \(h=(t-s)/49\), and endpoints \((x-s)/49,(x+Y-s)/49\). Split \(C^\times\) into its 42 fixed residues modulo \(43\). On each, both quotients are units at \(3,7,43\), odd, and \(1\bmod4\). Put \(T=\{3,7,43\}\), and let \(\mathcal I\) be the other inert primes. The square of the one-label mean coefficient is
\[
 \beta_\times^2=
 2\prod_{p\in T}\frac{p+1}{p-1}
  \prod_{p\in\mathcal I}(1-p^{-2})^{-1}.
\]
Equivalently, the nonroot multiplier is \(44/43\) on each of the two means. The first moments follow by subtracting the fixed-progression Selberg–Delange expansions at both physical quotient endpoints. [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

For \(p\in\mathcal I\), write \(v=v_p(h)\). The exact local mass for valuations \(v_p(m)=2a,\ v_p(m-h)=2b\) is
\[
 \begin{cases}
 (1-p^{-1})p^{-2\max(a,b)}, & a\ne b,\ v=2\min(a,b),\\
 (1-2/p)p^{-2a}, & a=b,\ v=2a,\\
 (1-1/p)p^{-2a}, & a=b,\ v>2a,\\
 0, & \text{otherwise}.
 \end{cases}
 \tag{1}
\]
For unequal valuations, the shift must have the smaller valuation. For equal valuations, division by \(p^{2a}\) leaves one or two excluded residues according as the divided shift is zero or a unit modulo \(p\). Summing (1) gives
\[
 \delta_p(h)=\left(\frac p{p+1}\right)^2 K_p(h),
 \qquad
 K_p(h)=(1-p^{-2})\sum_{j=0}^{v_p(h)}p^{-j}.
\]

The reference Selberg denominator uses \(2/(p-2)\) on \(\mathcal I\). Its leading constant is
\[
 C_s=\frac2\pi\prod_{p\in T}\frac{p-1}{p+1}
       \prod_{p\in\mathcal I}
       \frac{1-p^{-1}}{(1+p^{-1})(1-2/p)}.
\]
The denominator at support \(R\) is \(C_s\log R(1+o(1))\), by the Euler product and the scalar Karamata theorem. A changed local weight \(u'\le u\) costs at most \((1+u)/(1+u')\) in the denominator, since the two sums are \(A+uB,A+u'B\) with \(B\le A\). The ratio of \(\prod_{p\in\mathcal I}(p/(p+1))^2/(1-2/p)\) to \(C_s\beta_\times^2\) is exactly \(\pi/4\). Taking \(\log R\) up to half \(\log X\) gives the \(\pi/2\) coefficient. [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) · [Scalar Karamata theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/)

For the endpoint budget, take both inert square roots \(\le X^\eta\), impose (1) exactly at primes dividing their lcm, and sieve the remaining primes. An assignment uses at most \(\operatorname{rad}([d_1,d_2])\) exact-valuation classes. The assignments and classes cost at most \(X^{4\eta}\). With \(R=X^{1/2-3\eta}\), the summed Selberg floor error is \(O(X^{1-2\eta}(1+\log X)^5)\). Larger square roots cost \(O(YX^{-\eta}+\sqrt X)\) by direct square-multiple counting. Both errors are negligible at \(Y/\log X\). Letting \(\eta\downarrow0\) after the window limit confirms the \(\pi/2\) upper bound, including the \(43\)-unit normalization.

Averaging over the native pairs with their shared-period kernel gives the true nonroot interval
\[
 \boxed{\quad -H_\times\ \le\ \liminf R_\times
       \ \le\ \limsup R_\times\ \le\ (\pi/2-1)H_\times.\quad}
\]
The physical decomposition multiplies the nonroot residual by \(81312/79507+o(1)\) and adds the root contribution. The root allowance below \(0.000151\) leaves the leading nonroot comparison unresolved.

## A sign obstruction with native gates and per-pair bounds

Here the inputs being tested are the fixed-panel arithmetic **first moments**, the exact valuation vetoes in those panels, and the per-pair upper sieve. The construction also gives the same conditional one-family laws in both examples.

For a fixed inert prime-power panel \(Q\), let \(f_Q(n-s)\) be the product of the normalized one-point multipliers for the actual quotient \((n-s)/49\). At depth \(p^k\), the multiplier is \(1+1/p\) for an observed even valuation below \(k\), zero for an observed odd valuation, and the actual residue-zero mean for the terminal class. At a literal target \(n\in C^\times\), set
\[
 a_s(n)=\frac{\beta_\times}{\sqrt{\log X}}f_Q(n-s).
\]
The shared label phases are thus read at the same actual integer \(n\) on both sides.

Use an independent symmetric sign \(Z_n\) at each target. Conditional on it, choose the label bits independently with probabilities \(a_s(n)(1+\tfrac34 Z_n)\) in the first family and \(a_t(n)(1\pm\tfrac34 Z_n)\) in the second. For fixed \(Q\) these probabilities are valid for large \(X\). Both choices preserve the label-by-label first moments and every observed valuation veto. The conditional law of either family alone is identical in the two constructions. For distinct pairs, the exact multipliers of \(a_s(n)a_t(n)\) are
\[
 \begin{array}{c|c}
 \text{pair} & \text{multiplier}\\ \hline
 \text{within either family} &25/16\\
 \text{cross, positive construction} &25/16\\
 \text{cross, negative construction} &7/16 .
 \end{array}
\]
Both positive multipliers are strictly below \(\pi/2\).

This obstruction passes to panels increasing sufficiently slowly. First fix a panel and let \(X\) become large enough for its physical progression floors and the probability bound. Then increase the panel along a diagonal. Each fixed-panel first moment is recovered by averaging the finer one-point multipliers. The finer pair kernel is bounded above by the full kernel times \(1+o(1)\), **uniformly in the shift**: omitted factors have lower bound \(1-p^{-2}\), and a depth-\(k\) terminal factor differs from the full one by at most \(p^{-k-1}\). The strict margin \(25/16<\pi/2\) therefore preserves the per-pair upper bound. Independent sampling across targets and concentration give deterministic realizations with \(o((\log X)^{-1})\) errors in the individual pair averages and matching fixed-cell first-moment coefficients. The short windows have enough targets for these estimates simultaneously over the polylogarithmically many labels and the slowly growing panel cells.

The two limiting cross products are \((25/16)H_\times\) and \((7/16)H_\times\), while their projected product is \(H_\times\). Their residuals are therefore \(\pm(9/16)H_\times\). One can keep the **actual arithmetic counts on all \(43\)-root branches** in both constructions. Even identical root data then leave opposite signs compatible with the stated nonroot inputs.

The construction does not impose the complete integer two-square test on its synthetic nonroot bits. A sign theorem needs an arithmetic estimate beyond their fixed-panel means, valuation vetoes, and the \(\pi/2\) envelope. For example, a signed estimate comparing the actual cross-pair total to \(H_\times\) with a leading coefficient would decide the question. The root bound by itself cannot supply that comparison.

## Exact replay

The replay checks the valuation table and the two rational pair multipliers. It also constructs actual nonroot targets where one literal native label is a true norm and the other has \(v_{11}=1\), in both directions and on both slices. The finite witnesses check the arithmetic gates separately from the asymptotic height ranges.

Run `python3 -I -B check.py`. Root exact valuation and finite native witnesses passed. The leading sieve bound and synthetic limiting construction await independent proof review; depends on #1941/#1945.
