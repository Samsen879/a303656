# A summable growing-rank family in the original Brun bins

Fix \(H=CX^{2/3}\), \(B=H/\log\log X\), \(L=1+\log X\), and \(v=X^\beta\) with \(0<\beta<1/87\). Use only the original bulk \(a_0\le Z-H\), with every real \(Z\in[X/3,X]\), the literal physical window \((Z,Z+H]\), and each phase \(73,181\bmod216\) separately. The spectrum at each marked squarefree denominator \(D>1\) is the complete original set \(u/(108D)\), \((u,D)=1\), with both signs summed. [Fixed-rank baseline, exact #3080 head](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

Use the original bins \(I_j=\{\pi\equiv1\bmod4:\ v^{2^{-j-1}}<\pi\le v^{2^{-j}}\}\) over primes, with cutoffs \(m_j=13+2j\). Fix \(\beta/2<b<\beta\). Define \(\mathcal F_X\) by choosing exactly one prime \(q\) in the dyad \([X^b,2X^b)\) in bin 0, and taking \(s_j=|D\cap I_j|\) in each bin \(j\ge1\) so that
\[
 s_j=0\quad\hbox{or}\quad h_j\le s_j\le j+12,\qquad
 h_j=\left\lceil\log_2(j+2)\right\rceil .
 \tag{1}
\]
The entire original bin is available for these choices. The unique bin-0 prime identifies the anchor without a multiplicity.

**Theorem.** Let \(T_D(Z)\) be the full two-sided signed spectrum at \(D\) in the original Brun coefficient system for one fixed phase. For every fixed \(\tau\ge1\),
\[
 \sum_{D\in\mathcal F_X}\tau^{\omega(D)}|T_D(Z)|
   \ll_{C,\beta,b,\tau}\frac{H(1+\log L)}{L^2}.
 \tag{2}
\]
The estimate is uniform in the original real start. In particular the unweighted rank-\(\ge k_0\) tail costs this bound times \(\tau^{-k_0}\). The allowed denominators include ranks \(\asymp(\log L)^2\) with nonzero original monomial coefficient.

## Signed extraction with remaining bin slack

For the original polynomial write \(U_j=\sum_{a<m_j}(-1)^a e_a\), \(V_j=e_{m_j}\), and \(\mathcal L=\prod U_j-\sum_j V_j\prod_{i\ne j}U_i\), with \(e_a\) elementary symmetric. Evaluate unmarked variables at their genuine \(t_\pi=y(\pi)R_\pi(A)/\pi\), \(y(\pi)=(\pi+1)/(2\pi-1)\). With \(l_j=m_j-s_j\), the extracted factors are
\[
 U_j^{(s_j)}=(-1)^{s_j}\sum_{a<l_j}(-1)^a e_a(t),
 \qquad V_j^{(s_j)}=e_{l_j}(t).
\]
The correction in \(\mathcal L\) keeps its sign. Let \(Q_j=\prod_{\pi\in I_j\setminus D}(1-t_\pi)\). The original bin bound \(\sum_{\pi\in I_j}2/\pi\le3\), together with \(R_\pi\le4\) and \(y(\pi)\le2/3\), gives \(\sum t_\pi\le4\), \(t_\pi\le8/15\) and \(Q_j\ge e^{-60/7}\). The alternating Bonferroni remainder at either parity gives, for \(l_j\ge1\),
\[
 |U_j^{(s_j)}-(-1)^{s_j}Q_j|\le e_{l_j}(t),\qquad
 V_j^{(s_j)}=e_{l_j}(t)\le Q_j e^{60/7}4^{l_j}/l_j!.
\]
Here \(l_0=12\), and \(l_j\ge j+1\) for all \(j\ge1\), even when no prime is marked there. The relative errors are summable uniformly in the occupancy: for \(j\ge3\) the factorial bound is at most \(e^{60/7}4^{j+1}/(j+1)!\), and the remaining bins have a bounded cost. Multiplying the upper factors and summing the corrections yields \(|P_D(A)|\ll\prod_j Q_j\), with an absolute constant independent of rank and the number of occupied bins.

Outside \(A(gA-n)(gA+n)\) the true local count is \(R_\pi(A)=4\), and \(t_\pi\ge2/\pi\). The exceptional integer is nonzero and \(O_C(X^3)\). The Mertens bound of #3080 charges \(O_{C,\beta}((1+\log L)/L)\), times the removed marked factors \(\prod_{\pi\mid D}(1-2/\pi)^{-1}\). The actual marked weight satisfies \(y(\pi)/(1-2/\pi)\le10/9\). Therefore
\[
 |y(D)P_D(A)|\ll_{C,\beta}(10/9)^{\omega(D)}(1+\log L)/L .
 \tag{3}
\]
[Original Brun bins, Section 4 of #2276](https://raw.githubusercontent.com/Samsen879/a303656/refs/heads/research/web4-o4-gap24-boolean-two-thirds/analysis/web4-o4-gap24-boolean-two-thirds/O4_round4_proof.md)

## Whole-spectrum localization and absolute rank summation

The cap in (1) gives \(D\le v^{15}\), since \(\sum_{j\ge1}(j+12)2^{-j}=14\). In particular \(D<X^{1/4}\), so the uniform height and short-interval conditions of #3080 apply at all growing ranks in this family.

For \(\ell\mid D\), write \(r=D/\ell\). Its projected period is \(108r\), with the actual phase and surviving gate \(r\mid m(m+24)\). If the row has \(K_\alpha\) phase classes modulo 108, CRT gives \(K_\alpha\prod_{\pi\mid r}R_\pi(A)\) surviving marks. The omitted weight is \(\mu(\ell)\prod_{\pi\mid\ell}R_\pi(A)/\pi\). Upon periodizing the full two-sided spectrum the mean at either literal endpoint is proportional to its own \(2F_i\), times
\[
 \frac{K_\alpha}{108D}\prod_{\pi\mid D}R_\pi(A)
                 \sum_{\ell\mid D}\mu(\ell)=0 .
\]
This cancellation keeps the same original optional factor across the projections. The remaining signed physical difference has the bound from #3076 and #3080:
\[
 {\bf1}_{Z<m\le Z+H}+\sum_{Y_i=Z,Z+H} O((1+|m-Y_i|/B)^{-9/2}).
\]
The two closed disks give upper equality and lower exclusion. The surviving-mark representation estimate and summable physical tails cost \(O_C((16/3)^hH/r)\) for \(h=\omega(r)\), uniformly at \(r\le X^{1/4}\). Its factors count the \(2^h\) assignments of surviving primes to the two true norms, the factor \(2^h\) for restoring those primes to \(r_2\), and the local sieve correction bounded by \((4/3)^h\). The divided forms keep resultant 24. The omitted factor in absolute value is at most \(4^{k-h}r/D\), \(k=\omega(D)\), so the sum over projections costs a rank factor \((28/3)^k\). Inserting (3) yields
\[
 |T_D(Z)|\ll_{C,\beta}
       (280/27)^k\,\frac{H(1+\log L)}{LD}.
 \tag{4}
\]
These absolute values are taken only after exact cancellation within the complete two-sided contribution at \(D\). [Exact physical periodization](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a) · [Uniform divided-form estimate and rank costs](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

For fixed \(t>0\), let \(\Lambda_j=\sum_{\pi\in I_j}1/\pi\le3/2\). The reciprocal mass of the \(s\)-prime sets in that bin is at most \(\Lambda_j^s/s!\). Consequently
\[
 \sum_{D\in\mathcal F_X}\frac{t^{\omega(D)}}D
 \le t\!\sum_{\substack{X^b\le q<2X^b\\q\ {\rm split}}}\frac1q
      \prod_{j\ge1}\left(1+\sum_{s\ge h_j}\frac{(3t/2)^s}{s!}\right)
 \ll_{t,b}\frac1L .
 \tag{5}
\]
Only the positive upper bound extends the product to unused bins or drops the upper occupancy in (1). For all sufficiently large \(j\) at fixed \(t\), the bin tail is at most \(2(e(3t/2)/h_j)^{h_j}\le2\,4^{-h_j}\le2/(j+2)^2\); the finitely many other factors are finite. Apply (5) with \(t=(280/27)\tau\) to prove (2). The factorial summation is over prime choices, without an independence assumption on native gates.

For actual large ranks take \(J=\lfloor\tfrac12\log_2 L\rfloor\) and choose \(j+1\) primes from each \(I_j\) for \(1\le j\le J\), as well as the anchor. The top endpoint of each of these bins is at least \(\exp(c_\beta\sqrt L)\), and the bottom endpoint is its square root. The split-prime number theorem gives more than \(j+1\) primes in each of these bins for all sufficiently large \(X\). This is rank \(1+\sum_{j=1}^J(j+1)\asymp(\log L)^2\), with all bin counts strictly below the original caps and hence \(\rho_v(D)=\mu(D)\ne0\). Conversely \(j=O(\log L)\) for any nonempty bin, so the maximal admissible rank is \(O((\log L)^2)\).

The native fixture has rank seven, a genuine bin-0 dyadic anchor, and two occupied later bins. The replay checks finite differences of the unextracted original polynomial, a true mark at a bin cap and one over that cap, the actual surviving forms, all 128 projected means, and both endpoint atoms. The theorem concerns the stated family of full two-sided spectra in the original bulk. It leaves the full Boolean estimate open.
