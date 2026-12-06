# The two-prime survivor at logarithmic smoothing

Fix \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(P=X^{\beta/2}\), \(L=1+\log X\), \(B=H/\log\log X\), and \(N=X/(256B)\). Use the complete balanced block \(D=pq\) of distinct primes \(P\le p<q\le2P\) split modulo 4. At every real start \(X/3\le Z\le X\) use the two literal endpoints of \((Z,Z+H]\), the phases \(73,181\bmod216\) separately, and the original bulk rows \(a_0\le Z-H\). The result concerns the term \(\ell=1,\ r_0=D\) in the Möbius decomposition of the reduced numerator, with neither marked prime removed. [Pinned one-prime predecessor](https://github.com/Samsen879/a303656/commit/c700edb53518c0878a865a13f8664a6e3f2a58a5) · [Original projection and weighted incidence](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

**Theorem.** For either literal endpoint and either disk exponential, the two-prime weighted incidence defined below satisfies, for all sufficiently large \(X\),
\[
 M^{(pq)}_{\mathrm{wt}}(w)\ll_{C,\beta}
 \begin{cases}
   Xw(1+\log L)/L^3,&1/N\le w\le c,\\
   Xw/L^3,&c\le w\le216P^2,
 \end{cases}
\]
where \(c>0\) is a small fixed constant. Consequently the signed packet \(N\le|\xi|<2N\) from this projection is \(O_{C,\beta}(H/L^2)=o(H/\log v)\), for each frequency sign. The constants are independent of the real start and of the phase.

## Literal marks and signed weight

Use the original primitive top \((s,t)\) with \(s\) odd and \(t\) even, \(g\in\{1,3\}\), \(n=6/g\), and a bottom origin \((c_0,b_0)\) satisfying \(sb_0-tc_0=n\). The integer shift \(j\) gives \((c',b')=(c_0+js,b_0+jt)\). Put
\[
 A=s^2+t^2,\quad x=(sc_0+tb_0)/A,\quad a_0=g^2A+n^2/A-12,\quad
 m(j)=a_0+A(x+j)^2=g^2A+(c')^2+(b')^2-12.
\]
The vectors \((gs-b',gt+c')\) and \((gs+b',gt-c')\) represent \(m(j)\) and \(m(j)+24\). Their ordered signed coordinates determine the determinant row and its shift, with the bottom origin taken once per top and \(g\).

At \(\xi=k/(108D)\) with \((k,D)=1\), the original harmonics are \(d=Df,\ h=kf\). In the \(\ell=1\) term the sum runs over the full dyadic numerator interval. Its marks modulo \(108D\) retain the original phase and satisfy \(D\mid m(j)(m(j)+24)\). There is one lift per mark and \(\mu(1)=+1\). For an optional split prime \(r\), let \(R_r(A)\) be the number of determinant-line roots of \(m(j)(m(j)+24)\bmod r\). Use the original signed coefficient
\[
 y(D)P_D(A), \qquad
 P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{r\mid f}y(r)R_r(A)/r.
\]
By the pinned signed extraction,
\[
 |y(D)P_D(A)|\ll_\beta L^{-1}W_g(A),\qquad
 W_g(A)=\prod_{\substack{r\mid E_g(A)\\r\equiv1\ (4)}}(1-2/r)^{-1},\quad
 E_g(A)=A(gA-n)(gA+n).
\]
Here and below the product index \(r\equiv1\ (4)\) means prime. On native bulk rows \(E_g(A)\ne0\) and \(|E_g(A)|\ll_C X^3\). Split-prime Mertens up to \(L\) and the height bound above \(L\) give \(W_g(A)\ll_C1+\log L\). With \(U=\sqrt L\), the same argument and the bounded Mertens ratio between \(U\) and \(L\) give \(W_g(A)\ll_C V_g(A)\), where
\[
 V_g(A)=\prod_{\substack{r\le U\\r\equiv1\ (4)}}\left(1+\frac{2}{r-2}{\bf1}_{r\mid E_g(A)}\right).
\]
The signed polynomial is taken first, before the absolute value. [Signed extraction and product](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d) · [Weight average in the one-prime predecessor](https://github.com/Samsen879/a303656/commit/c700edb53518c0878a865a13f8664a6e3f2a58a5)

At \(Y_i=Z+iH\), put \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\), and \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). For a disk exponential with either sign, choose the nearest integer \(j\) in each mark to \(-x\mp F_i\), with deterministic ties. Then \(\delta=|x+j\pm F_i|\le54D\). Define \(M^{(pq)}_{\mathrm{wt}}(w)\) by summing \(|y(D)P_D(A)|\) over these marks with \(\delta\le w\), using only rows with \(20\lambda_i>N\). The signed numerator sum, including its \(1/(108D)\) normalization, costs \(O(\min(1,1/(N\delta)))\). This follows from the geometric sum and partial summation: on the literal dyadic support the sup norm plus variation of \(\widehat J_1(\xi/\lambda_i)/\xi\) is \(O(1/N)\). The endpoint with \(20\lambda_i\le N\) contributes zero. On an active endpoint
\[
 \sqrt{AB}+\sqrt{AR_i}>X/5120.
\]
Since \(A,R_i\ll_C X\) and \(B=o(X)\), both \(A\) and \(R_i\) are \(\gg_C X\) there. In particular \(F_i\ll_C1\). [Literal kernel and support](https://github.com/Samsen879/a303656/pull/2353) · [Geometric localization](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

## Near: both reciprocal primes from a fixed resultant

If \(1/N\le w\le c\), the quadratic expression puts \(m(j)\) in an interval \(I\) about \(Y_i\) of length \(Y\asymp_C Xw\), with all values comparable to \(X\). Enlarge by one at either end if necessary. For fixed \(D\), the ordered signed vectors above inject the rows and selected shifts into the pairs counted by \(r_2(m)r_2(m+24)\).

Each prime of \(D\) divides exactly one of \(m,m+24\). For one of the four assignments write \(ab=D\), \((a,b)=1\), \(a\mid m\), \(b\mid m+24\). Let \(0\le m_0<D\) be the actual CRT class and write \(m=m_0+D u\). The divided forms are
\[
 Q_1(u)=bu+m_0/a,\qquad Q_2(u)=au+(m_0+24)/b .
\]
Their resultant is \(24\) and the product has discriminant \(24^2\) and height \(O(D)\). Both are primitive: a prime dividing one slope leaves the corresponding constant nonzero by the opposite divisibility condition and the fact that the prime does not divide 24. The product has one root at primes dividing \(24D\) and two at every other prime. In particular it has no fixed prime divisor. Also \(r_2(m)r_2(m+24)\le4r_2(Q_1(u))r_2(Q_2(u))\) by the split-prime Euler factors.

Apply Nair–Tenenbaum Corollary 3 to \(Q_1,Q_2\) with weights \(r_2/4\). Its starting scale \(x_0\asymp X/D\gg D\) and length \(y_0\asymp Y/D\gg x_0^{1/4}\) meet the hypotheses with \(\delta=1,\epsilon=1/64\). The discriminant parameter in Theorem 1 is fixed and the weight class is fixed, since \(r_2(n)/4\) is multiplicative and bounded by the divisor function. The sieve product is \(O((\log x_0)^{-2})\) uniformly, as the corrections at \(2,3,p,q\) are bounded. For either divided form its prime-power root count is one except at primes dividing its slope, where it is zero. Each harmonic factor in the corollary is \(O(\log x_0)\) by the split-prime product, since the weight at a split prime is two, at an inert prime zero, and higher powers contribute a bounded factor. Thus
\[
 \sum_{\substack{m\in I\\D\mid m(m+24)}}r_2(m)r_2(m+24)\ll_C Y/D .
\]
Summing \(1/D\) over the balanced block costs \(O_\beta(L^{-2})\). Using \(W_g\ll 1+\log L\) proves the near estimate. [Nair–Tenenbaum Corollary 3 and Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

## Far: complete the marked determinant rows

For \(w\ge c\) each actual selected shift on an active endpoint has \(|x+j|\ll_C w\). For a fixed \(D\) the shift \(j\) identifies the mark uniquely. Let \(C_D(w)\) count the rows and shifts with \(|x+j|\ll_C w\) and both true divisibility conditions, weighted by \(V_g(A)\). The bound on the actual signed polynomial gives \(M^{(pq)}_{\mathrm{wt}}(w)\ll_\beta L^{-1}\sum_D C_D(w)\). We prove the following uniform count without separating the two prime gates:
\[
 C_D(w)\ll_C Xw/D+O_{C,\varepsilon}(X^{3/4+\varepsilon}D^{3/2}).
 \tag{1}
\]

Choose the largest signed pivot \(\sigma Q\) of the top with \(Q>0\), and let \(u\) be the other coordinate. The active restriction gives \(Q\asymp_C\sqrt X\). Write the corresponding bottom coordinate as \(z\), its companion as \(t_*\), so the determinant is \(\sigma Q\,t_*-uz=n'\), with \(n'=n\) or \(-n\) according to the chart. Since \(x+j=z/(\sigma Q)+n'u/(\sigma Q A)\), the actual range implies \(|z|\le K_C Qw\) for \(w\ge c\). Overcount by this fixed interval, with its exact integer endpoints, allowing both chart pieces and dropping the parity and phase only in this positive upper bound. Retain \((u,Q)=1\) and both genuine local norm gates.

Fix \(u\bmod D\). At each prime of \(D\) the determinant line has at most four marked bottom residues. Indeed \(m\) and \(m+24\) restrict to quadratics with coefficient \(A\) along the line. If \(A=0\) modulo that prime, the linear coefficient is a unit, since the dot product squared plus \(n^2\) equals \(A\) times the bottom norm, and the prime does not divide \(2n\). At a prime dividing \(Q\), any residue \(u\) that is not a unit is excluded by primitivity. CRT gives at most 16 marked bottom pairs modulo \(D\) for each \(u\bmod D\), and at most \(16D\) branches at each pivot.

Put \(G=(D,Q)\) and \(J=D/G\), so \((J,GQ)=1\). In one branch let \(z_*\) be the pivot-bottom mark modulo \(J\) and \(t_0\) the companion mark modulo \(G\). Write \(z=z_*+J v'\). The determinant condition with this companion digit is equivalent to
\[
 v'\equiv \bar J\big((\sigma Q t_0-n')\bar u-z_*\big)\pmod{GQ}.
\]
Here \(u\) is a unit modulo \(GQ\). The companion mark modulo \(J\) follows from the determinant because \(\sigma Q\) is a unit there, while the pivot-bottom mark modulo \(G\) follows because \(u\) is a unit there. Thus this one inverse congruence is equivalent to the integer determinant and all bottom digits at the two primes. In particular \(G=1\), \(G\) one prime, and \(G=D\) use the same formula. Reducing \(GQ\) to \(Q\) when \(G>1\) would discard a genuine companion digit.

In each branch count the variable in a fixed interval in one inverse class \(d\bar u+e\bmod M\), where \(M=GQ\) and \((d,M)\le n\), since \(G\mid Q\). The zero Fourier term of the interval count is \(O(w/D+1/Q)\) in each branch. At a given \(u\) there are at most sixteen branches. The weighted count of tops in the box is \(O_C(X)\): expand \(V_g\) over squarefree \(d_0\le U^U\le\sqrt X\), and use the at most \(6^{\omega(d_0)}d_0\) residue pairs of \(E_g=0\bmod d_0\). This root count follows by fixing one coordinate and solving up to three equations in the square of the other. The box charge for \(d_0\) is \(O_C(X6^{\omega(d_0)}/d_0)\) and its weighted sum is bounded by the convergent product \(\prod_\pi(1+12/[\pi(\pi-2)])\). Since \(D=o(Q)\), the zero term is \(O_C(Xw/D)\).

For each branch the nonzero Fourier coefficient at \(h\bmod M\) is \(O(1/\min(h,M-h))\), since complete interval periods cancel. The normalized Fourier coefficient sum in absolute value of \(V_g(Q^2+u^2)\) is bounded by \(\prod_{\pi\le U,\ \pi\equiv1(4)}(1+12/(\pi-2))\ll L^{O(1)}\): each factor tests at most six \(u\)-residues. The specified class \(u\bmod D\) has normalized Fourier coefficient sum one. After expanding these periodic functions, complete the \(u\)-interval modulo \(M\) with each resulting linear twist. An interval of length at most \(2Q+1\) splits into at most three pieces of length at most \(M\), and the normalized Fourier coefficient sum with any real linear twist on each piece is \(O(1+\log M)\) by the geometric sum. The complete sum at \(h\) is now bounded by \(\tau(M)\sqrt{M n (h,M)}\) by Weil–Estermann. Finally
\[
 \sum_{1\le h\le M/2}\frac{\sqrt{(h,M)}}h
 \le \sum_{d_0\mid M}\sqrt{d_0}\sum_{\substack{1\le h\le M/2\\d_0\mid h}}\frac1h
 \le \tau(M)(1+\log M).
\]
The error per branch is \(O(\sqrt M\,\tau(M)^2 L^{O(1)})\). Summing over \(O_C(\sqrt X)\) pivots and at most \(16D\) branches with \(M\le DQ\) proves (1). The estimate is uniform in the interval endpoints and charges the shared-pivot branches with their actual modulus. [Weil–Estermann bound, equation (3.28) preceding statement](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12663)

Now \(\sum_D1/D\ll_\beta L^{-2}\). There are at most \(4P^2\) integers \(D\) in the block. The summed error in (1) is \(O_{C,\varepsilon}(X^{3/4+\varepsilon}P^5)=o(X/L^2)\), for instance with \(\varepsilon=1/32\) and \(\beta<1/87\). Multiplication by the signed-polynomial allowance \(L^{-1}\) proves the far estimate.

## Dyadic sum and endpoints

Sum \(M^{(pq)}_{\mathrm{wt}}(w)/(Nw)\) at doubling scales from \(1/N\) to \(54D_{\max}\le216P^2\), with the first scale counting the closest marks and the last cut at \(54D_{\max}\) if needed. There are \(O(L)\) scales. The near bill is \(O(X(1+\log L)/(NL^2))=O(H/L^2)\) and the far bill is \(O(X/(NL^2))=O(H/(L^2\log\log X))\). This holds separately at the original two endpoints, with both exponential and numerator signs. Taking the literal difference preserves the physical convention of closed upper disk minus closed lower disk. Any separate integral endpoint atom in the full physical formula uses the inherited \(O_\varepsilon(X^\varepsilon)\) bound once via the fixed norm pair and the signed divisor bound.

The band contains actual harmonics. For each \(D\), imposing a top class by CRT in the native primitive annulus of #3015 leaves a genuinely marked progression, and \(A,R_i\asymp X\) makes its endpoint plateau contain this band on the subannulus \(X/16<A<X/8\). A direct example of the class uses \(s,t\equiv 11,8\bmod216\), \(s-t=3\), \(c_0=b_0=2\), and \((s+t)^2\equiv-1\bmod D\). Then \(A\equiv4\bmod D\) and \(m(j)\equiv4j(s+t+j)\bmod D\). Either base phase combines by CRT with \(j\equiv0\bmod D\). The affine row can be placed in the annulus since \(D=o(\sqrt X)\), and the original coefficient at \(d=D\) is \(+1\). The replay checks both phases, all four divisibility assignments, and a nonzero signed optional subtotal. It also checks why the far range needs its own argument: the mark \(j\equiv0\bmod108,\ j\equiv-(s+t)\bmod D\) at \(Z=a_0+A/4\) has phase 181 and every representative satisfies \(j^2+1\equiv0\bmod D\). Place this adverse row with \(A/X\) close to \(1/2\), so \(X/3\le Z\le X\), \(a_0\le Z-H\), and \(x=O(X^{-1/2})\). The congruence forces physical displacement \(\gg XD\), even for the nearest representative. [Native far obstruction and annulus](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

The estimate covers this one bulk balanced-block projection and this dyadic band at logarithmic smoothing. Its sign convention is the \(\ell=1\) term of the original identity, and the finite replay checks the local reductions, independently of the analytic estimates. Other denominator blocks, frequency bands, turning rows, and the full pointwise Boolean estimate are outside this theorem.
