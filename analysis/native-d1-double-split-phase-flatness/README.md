**The double-split search excludes a seventh row in \(572{,}522{,}496\) reciprocal assignments across the 14 pinned opposite-boundary minus parts.** Neither relative placement of the split factors produced a joint quotient hit at \(956353\) and \(5301533\). A separate literal double-split control passes rows \(29,956353\), ordinary height, both heads, both Gaussian identities and all 42 inert conditions. It is a two-row control.

The phase calculation also gives a reusable distinction. The lower height brackets can have a nonzero mixed shift, but the **selected physical phases add exactly** whenever all four corners are feasible for these stock pieces.

### Exact scope and target transport

The eight verified splitter primes occupy six blocks. There are 26 pairs of primes belonging to distinct blocks, across 15 distinct pairs of removed blocks. For a pair \(q\mid g_1,\ r\mid g_2\), orient the plus divisor so that it contains \(q\). Up to plus reciprocity, the new part \(f\) is then exactly one of
\[
f=qrm,\qquad f=q(g_2/r)m,
\]
where \(m\) runs over the stock with both blocks removed. These are the two relative placements. The sectors are disjoint. In the two blocks with more than one tested splitter, the block is larger than the product of those two primes, so selecting one prime and selecting the complement of the other give different allocations.

For each fixed factor \(x\in\{qr,q(g_2/r)\}\), divide the previous row target by \(\Gamma_p(x)=\chi_2(x)x^{2\ell_p}\). This transports the target exactly to the remaining stock. I reused 15 half-product joins for the 52 sectors. There were 3,952 joint keys and zero matches. The count is \(52\cdot14\cdot786432\) assignments. Other internal splits, more than two splits, and other minus backbones remain open.

### Mixed bracket and physical phase

Let \(j(f)\) be the largest head-compatible phase with \(f3^{j(f)}\le\sqrt S\). For a stock piece \(x\), choose \(h_x\) with \((-1)^{h_x}=\chi_2(x)\) and \(1\le\rho_x=x/3^{h_x}<9\). If \(t=f3^{j(f)}/\sqrt S\), the exact double-split bracket is
\[
j(qrf)=j(f)-h_q-h_r-2\nu,
\qquad
\nu=\begin{cases}
0&t\rho_q\rho_r\le1,\\
1&1<t\rho_q\rho_r\le9,\\
2&t\rho_q\rho_r>9.
\end{cases}
\]
The comparisons can be made by squaring and comparing integers. The lower bracket need not compose additively.

For the **physical** phase, the original height bound implies
\[
85(2V-2A)<314S,\qquad
\frac5{17}<\frac{d^2}{S}<\frac{17}5 .
\]
Hence the ratio of any two physical plus divisors lies strictly between \(5/17\) and \(17/5\). After multiplication by \(x\), that ratio must be \(\rho_x9^j\) for some integer \(j\). Two such ratios could fit only if \(\rho_x\in[45/17,17/5]\). I checked by integer comparisons that **all 16 pieces** \(q\) and \(g/q\) lie outside that interval after normalization. Thus the physical phase displacement for each piece is fixed whenever both endpoints exist. On a fully feasible quartet the two displacements add, independent of the order of the splits.

For \(q=40801,\ r=651169\), with blocks 11 and 14 removed, the quartet at minus code `43251087` and half-addresses `(1417,234)` gives:

| Plus multiplier | Lower head bracket | Selected physical phase | \(U\bmod2^{32}\) | Physical rows | Inert failures |
|---|---:|---:|---:|---|---|
| \(1\) | 22256 | 22258 | 1234101851 | \(53\) | \((23,1)\) |
| \(q\) | 22248 | 22248 | 1234735963 | \(29\) | \((11,1),(11,5)\) |
| \(r\) | 22244 | 22246 | 1274980699 | None | None |
| \(qr\) | 22234 | 22236 | 182577243 | None | \((11,1),(11,5)\) |

The lower brackets have mixed difference \(-2\), while the physical phases have mixed difference \(0\). The separate two-row control uses minus code `43598763`, half-addresses `(1359,223)`, multiplier \(qr\), and phase \(21619\). Its tag is \(3137886747\). Both Gaussian products, all seven physical rows, and all 42 inert conditions were checked on each literal integer.

### Offline replay

Run `python3 verify.py` from this directory. The bundled pinned stock and evaluator are from #2103. This extends #2107 to distinct block double splits; no full original-domain exclusion.
