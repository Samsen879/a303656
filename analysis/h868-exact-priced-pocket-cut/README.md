# Exact price of a physical head-pocket cut

**The verified pocket cut raises the \(H=868\) integer lower bound to \(457{,}418{,}613\)**, an improvement of \(4{,}867{,}232\). In the branch omitting the dyadic rejection mask of \(1\bmod4\), the strengthened fractional relaxation has exact value
\[
L=\bigl(2^{6701}3^{1876}(7\cdot11\cdot19)^{2500}\bigr)^{1/1250},
\qquad 457{,}418{,}612<L<457{,}418{,}613.
\]
The branch containing that mask retains its \(693{,}479{,}556\) lower bound. These bounds apply with both heads optional and at most three useful reserve primes.

### Pricing the pocket cut

For a row with prime \(p\), mask \(A\), and price \(q=p^e\), let \(s(p,A)\) be its coefficient in the verified cut \(x_X+x_Y-z_{\mathcal P}\le1\). It is \(+1\) for the specified head masks, \(-1\) for reserve rows in \(7\bmod19\) or \(3\bmod23\), and zero otherwise. A nonempty reserve mask determines its residue modulo \(p\), so keeping the cheapest row per mask preserves this coefficient at every depth.

With \(r(A)=\lceil |A\cap\{4,8,368\}|/2\rceil\), the exact dual checks
\[
\left(\prod_{h\in A}W_h\right)G^{[p\ge7]}J^{r(A)}
\le C_p\,q^{1250}V^{s(p,A)} .
\]
All weights, credits, and multipliers are at least one. A complete certificate buys exactly three useful reserves, has total rank at least two, and has total pocket coefficient at most one. Multiplying the inequalities gives
\[
M^{1250}\ge \frac{\prod_hW_h\,G^3J^2}{V\prod_p C_p}=L^{1250}.
\]

The matching fractional cover has denominator 1,250. It buys exactly one unit at each of \(7,11,19\), has rank exactly two, and saturates the pocket cut with head masses \(312/1250,\ 938/1250\) and zero pocket mass. Thus the new bound is exact for this relaxation, even with those reserve primes fixed. The known physical witness \(8{,}024{,}723{,}518=868+10017^2+89019^2\) remains a positive control and satisfies the pocket cut at equality. Its modulus is between 48 and 49 times \(L\).

### Exact replay

The replay checks the 17 projected residuals for the reserve-count cut, the eight head pairs for the pocket cut, and the rational inequalities over the finite row menus. It uses the all-depth cutoffs \(L_2+4\) at 2 and the first even \(E\) with \(E-1>L_p\) at odd primes, where \(L_p\) is the maximum pair valuation among shifts and endpoint. At those cutoffs a deeper row has at most one unresolved element. If it is a shift \(z\) requiring rejection, \(z+3\cdot2^{E-2}\) or \(z+p^{E-1}\), respectively, restores its rejection while preserving the other statuses. Outside the difference-factor primes, masks are singletons and the tail inequality is checked at 199.

Run `python3 verify.py`. The improved rounded lower bound is not a new global modulus optimum; a matched fractional cover proves the exact remaining relaxation value.
