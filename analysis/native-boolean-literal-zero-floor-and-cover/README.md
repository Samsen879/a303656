# Literal 43-adic zero floor and a conditional covariance criterion

**Prevalence approaching \(1\) is false in general for a single live exponent subband, even when all its Boolean factorial moments have the previously proved orders.** On the published slice-179 five-row address, I found a live subband with a permanent zero fraction of at least \(42/1849\). This is an obstruction for true two-square hits, not just for split-smooth hits. The same obstruction disappears when other live classes are admitted. For that larger band, the missing input is a conditional average covariance estimate.

### A literal zero set inside a live address

Use the #2052 address \(n\equiv644012603\bmod695533608\), whose frozen winner is \((0,8)\bmod(2,18)\). In any fixed power band \(3^c,5^d\in[X^{b_0},X^{b_1}]\), \(0<b_0<b_1<1/2\), restrict to
\[
c\equiv10\pmod{27090},\qquad d\equiv8\pmod{27090}.
\]
This subband has \(\asymp(\log X)^2\) labels. Its remainders are units at the original odd primes, and all shifts satisfy \(3^c+5^d\equiv367\bmod43^2\). [#2052, frozen address and winning phase](https://github.com/Samsen879/a303656/pull/2052/files)

For every physical integer with \(n\equiv367+43j\bmod43^2\), \(1\le j\le42\), **every** remainder in the subband has \(v_{43}=1\). CRT gives these integers a fraction \(42/1849+O(1/Y)\) of the original address in \(X<n\le X+Y\), with a fixed implied constant. If \(B\) counts true hits in this subband and \(\mu=\mathbb E B>0\), Cauchy–Schwarz also gives
\[
\frac{\operatorname{Var}B}{\mu^2}
\ \ge\ \frac{\Pr(B=0)}{1-\Pr(B=0)}
\ \ge\ \frac{42}{1807}-o(1).
\]
Thus an unconditional covariance estimate with relative error \(o(1)\) is impossible for this subband. More generally, freezing a live class modulo the squares of any fixed set \(S\) of fresh inert primes gives a common zero fraction at least \(1-\prod_{p\in S}(1-(p-1)/p^2)-o(1)\). The periods and constants depend on \(S\).

The live classes anchored at \((12,8)\) and \((16,8)\), with the same periods, have shifts \(17\) and \(36\bmod43\), while the blocked class has shift \(23\bmod43\). For **every** residue modulo \(43^2\), at least two of the three classes have unit remainders at \(43\). On each refined address one can therefore use the previous fixed-cell occupancy theorem with an eligible class. In particular, the larger band has positive occupancy even inside each of the 42 addresses where the first subband is identically zero. Here is an exact finite control with two true hits on one of those blocked addresses.

Run `python3 -I -B verify.py` to reproduce the exact CRT and integer-square controls. The replay also checks that every residue admits at least two alternative live classes with unit 43-adic remainders.

### The covariance estimate that would give decay

Partition a fixed physical cell into finitely many exact residue addresses \(R\). In each covered address choose a compatible label subfamily and let \(B_R=\sum_i I_i\) count its true hits. Write \(w_R\) for the physical address fraction, \(\mu_R=\mathbb E_R B_R\) and \(V_R=\operatorname{Var}_R B_R\). For the full label band,
\[
\Pr(B_{\rm full}=0)\le
\Pr(\text{uncovered addresses})+
\sum_{R\ {\rm covered}}w_R\frac{V_R}{V_R+\mu_R^2}.
\]
This follows from \(B_{\rm full}\ge B_R\) on each covered address and Cauchy–Schwarz there. The variance bound is sharp from a mean and variance alone, with equality when all positive counts equal one constant.

In the \(43^2\) example every address is covered, and the existing theorem supplies \(\mu_R\gg_R(\log X)^{3/2}\). The new input sufficient for a decay rate is the **one-sided, address-conditioned** estimate
\[
\sum_{i\ne j}
\bigl(\mathbb E_R I_iI_j-\mathbb E_R I_i\,\mathbb E_R I_j\bigr)
\ \ll_R\ \mu_R^2(\log X)^{-\delta}
\quad(\delta>0).
\]
The diagonal costs at most \(\mu_R\). This estimate would give \(O((\log X)^{-\delta}+(\log X)^{-3/2})\) zero probability in the full band. It asks only for an aggregate over pairs, with no uniform asymptotic for a prespecified pair.

Even exact leading data through an arbitrary **fixed** moment order need care. For any fixed \(K\ge1\), let \(Z\) have binomial weights \(\binom{K+1}{j}/2^K\) on the even \(j\)'s, or those same weights on the odd \(j\)'s. Given \(Z\), take \(N\asymp(\log X)^2\) Boolean variables with success probability \(Z/\sqrt{\log X}\), independently in this abstract model. The finite-difference identity makes *every specified joint hit probability* through order \(K\) identical in the two models. Both have the right factorial-moment orders at every fixed positive order. Yet their zero probabilities tend to \(2^{-K}\) and \(0\), respectively. The literal \(43\)-adic example shows how a shared zero event can arise without any probabilistic model.

I have no bound of the required covariance size for the larger native band. The zero floor applies only to the frozen subband, and the conditional criterion gives no global zero-rate claim.

The input moment theorem is [#2065](https://github.com/Samsen879/a303656/pull/2065). The permanent zero fraction is a lower bound for the specified subband only. The passing alternatives give positive occupancy, not occupancy tending to one. The covariance estimate is stated as a missing sufficient input, not claimed.