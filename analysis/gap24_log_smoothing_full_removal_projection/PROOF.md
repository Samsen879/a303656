# The full-removal projection at logarithmic smoothing

Fix \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), \(L=1+\log X\), \(P=X^{\beta/2}\), and \(B=H/\log\log X\). Use the original bulk rows \(a_0\le Z-H\), every real \(X/3\le Z\le X\), the physical interval \((Z,Z+H]\), and each phase \(\alpha=73,181\bmod216\) separately. Take the complete block of distinct split primes \(P\le p<q\le2P\), \(D=pq\), and a dyadic band \(N\le|\xi|<2N\) at \(N=X/(256 B)\). Only the Möbius term \(\ell=D\), equivalently \(r_0=D/\ell=1\), is treated. This is an additive projection term in the original reduced-frequency identity. [Exact #3029 head](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) · [Literal endpoints and multipliers](https://github.com/Samsen879/a303656/pull/2353)

**Result.** At each literal endpoint, and each disk exponential, the full-removal part of the weighted incidence in #3029 satisfies
\[
M^{(1)}_{\mathrm{wt}}(w)
  \ll_{C,\beta} Xw\,\frac{1+\log L}{L^3},\qquad w\ge1/N.
\tag{1}
\]
Its contribution to the signed dyadic packet, with either frequency sign and the exact two endpoint multipliers, is \(O_{C,\beta}(H/L^2)\). This pays this projection at \(B=H/\log\log X\). The one-prime and two-prime survival projections are outside the result.

## The bound uses the signed Brun polynomial itself

In the original determinant-six chart put \(n=6/g\), \(A=s^2+t^2\), \(x=(sc+tb)/A\), and \(a_0=g^2A+n^2/A-12\). Then \(m(j)=a_0+A(x+j)^2\) and \(m(j)+24\) are the paired norms. Use the native split-prime root count
\[
R_p(A)=4-2{\bf1}_{A=0\ (p)}
             -{\bf1}_{gA=n\ (p)}-{\bf1}_{gA=-n\ (p)}.
\]
Write \(t_p=y(p)R_p(A)/p\) with \(y(p)=(p+1)/(2p-1)\). The exact optional polynomial is \(P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f}t_p\). It is the coefficient of the two variables indexed by \(D\) in the original multiaffine Brun polynomial, with all other variables evaluated at \(t_p\). This keeps the signs of the original \(\rho_v\). [Brun bins and weights, #2276](https://github.com/Samsen879/a303656/pull/2276) · [Marked root counts](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

In bin \(j\) with cutoff \(m_j=13+2j\), the original factors are \(U_j=\sum_{r<m_j}(-1)^r e_r\) and \(V_j=e_{m_j}\), and the full polynomial is \(\prod_j U_j-\sum_j V_j\prod_{i\ne j}U_i\). Let \(s_j\) be the number of primes of \(D\) in bin \(j\), and let \(Q_j=\prod_{p\ {\rm optional\ in\ bin}\ j}(1-t_p)\). Coefficient extraction on the marked \(s_j\) variables leaves
\[
U_j^{(s_j)}=(-1)^{s_j}\sum_{r<m_j-s_j}(-1)^r e_r(t_{\rm optional}),
\qquad V_j^{(s_j)}=e_{m_j-s_j}(t_{\rm optional}).
\]
Because different bins use disjoint variables, the full extracted expression is exactly \(\prod_j U_j^{(s_j)}-\sum_j V_j^{(s_j)}\prod_{i\ne j}U_i^{(s_i)}\). These formulas include both parities of the truncated \(U_j^{(s_j)}\).

The original bin bound \(\sum_{p\ {\rm in\ bin}}2/p\le3\) implies \(\sum t_p\le4\), since \(y(p)\le2/3\). Also \(0\le t_p\le8/15\), so \(Q_j\ge\exp(-60/7)\) by \(-\log(1-t)\le 15t/7\). Bonferroni at the shifted cutoff and \(e_h(t)\le4^h/h!\) give
\[
|U_j^{(s_j)}|\le Q_j(1+E_j),\qquad |V_j^{(s_j)}|\le Q_j E_j,\qquad
E_j=e^{60/7}\frac{4^{11+2j}}{(11+2j)!}.
\]
Here \(m_j-s_j\ge11+2j\) and the factorial ratio decreases in this range. Therefore, with an absolute finite constant \(K=e^{\sum_j E_j}(1+\sum_j E_j)\),
\[
|P_D(A)|\le K\prod_{\substack{p\le v,\ p\equiv1\ (4)\\p\nmid D}}(1-t_p).
\tag{2}
\]
This bound uses the original signed truncations, including their correction terms.

The exceptional integer \(E=A(gA-n)(gA+n)\) is nonzero on the original rows. In fact \(A\equiv1\bmod4\). The only integral possibility \(gA=n\) would be \(g=1,A=6\), excluded by this parity. Also \(A\ll_C X\) in the bulk, so \(|DE|\ll_C X^{3+\beta}\) on the block. At split primes not dividing \(DE\) we have \(R_p(A)=4\) and \(t_p\ge2/p\). The fixed-modulus Mertens product gives
\[
|P_D(A)|\ll_{C,\beta}
  \frac1{\log v}\prod_{\substack{p\mid DE\\p\equiv1\ (4)}}(1-2/p)^{-1}
 \ll_{C,\beta}\frac{1+\log L}{\log v}.
\tag{3}
\]
For the second inequality, primes at most \(L\) cost \(O(1+\log L)\) by the same split-prime Mertens product. Beyond \(L\), the sum of \(1/p\) over prime divisors of \(DE\) is at most \(\log|DE|/(L\log L)=O_C(1/\log L)\). The logarithms of their inverse factors are \(O(1/p)\). [Fixed-modulus product in the original Brun proof](https://github.com/Samsen879/a303656/pull/2276)

## Full removal and the pointwise endpoint count

The original modes of split denominator \(D\) have \(\xi=k/(108D)\), \((k,D)=1\), and original harmonics \(d=Df,\ h=kf\). In the Möbius term \(\ell=D\), write \(k=D u\). The projected period is 108. Every mark on this period is precisely a native phase class, and it has \(R_p(A)R_q(A)\) lifts through the original split gate by CRT. The phase mark and exact endpoint transform are independent of \(D\) in this term. Its common kernel coefficient is the sum of \(y(D)P_D(A)R_p(A)R_q(A)/D\) over the block, with \(\mu(D)=1\) for these semiprimes. In particular the sum of its absolute coefficients is bounded using (3) by
\[
\ll_{C,\beta}\frac{1+\log L}{\log v}
       \left(\sum_{P\le p\le2P}\frac1p\right)^2
\ll_{C,\beta}\frac{1+\log L}{L^3}.
\tag{4}
\]
The last step is the prime count on \([P,2P]\) with \(\log P\asymp_\beta L\). This counts lift weights in this projection only. [Fixed-modulus prime count](https://abel.math.harvard.edu/~elkies/M229.26/index.html)

For each phase mark choose the nearest representative \(j\) modulo 108 to \(-x\mp F_i\) for the chosen endpoint exponential, where \(F_i=\sqrt{(Y_i-a_0)/A}\), \(Y_i=Z+iH\). Set \(\delta=|x+j\pm F_i|\le54\). On one row distinct marks give distinct representatives, each in the original phase. For \(w\ge c>0\) the unweighted count of hits \(\delta\le w\) is \(O_C(Xw)\) by the \(O_C(X)\) bulk-row cap and the \(O(1+w)\) integer points per row.

For smaller \(w\) use actual paired norms: \(A,R_i=Y_i-a_0\ll_C X\), so the hit is carried by an integer \(m(j)\) within \(C_1 Xw\) of \(Y_i\) by \(2\sqrt{A R_i}\,w+Aw^2\). Choose \(c\) fixed small enough that this interval is inside \([X/6,4X]\) and shorter than its left endpoint. A row and its chosen \(j\) inject into the signed ordered representations of \(m(j)\) and \(m(j)+24\) given by the original matrix. The interval length is \(\gg X/N\gg_C X^{1/2}\) for \(w\ge1/N\), so
\[
\sum_{m\in I}r_2(m)r_2(m+24)\ll_C |I|.
\tag{5}
\]
Indeed apply Nair–Tenenbaum Corollary 3 to \(m,m+24\) and \(r_2/4\) on both forms. The forms are coprime, with no fixed prime divisor of their product. The prime-power values are bounded by the exponent plus one. The two-root sieve product is \(O((\log X)^{-2})\) and each corresponding harmonic representation factor is \(O(\log X)\), using the split-prime Euler factors. Take the short-interval exponent below \(1/2\). An integral interval endpoint is included by enlarging the counting interval by one if necessary. This is an upper count at the literal real endpoint, not an average over starts. [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

Multiplying this \(O(Xw)\) near and far count by (4) gives (1). The genuine signed numerator interval of the full-removal term has geometric kernel bounded by \(\min(1,1/(N\delta))\) after the base normalization: the endpoint profile divided by \(\xi\) has sup norm and variation \(O(1/N)\) on the literal dyadic support. Sum (1) at \(w=1/N,2/N,\ldots\) to 54, so the cost is
\[
O_{C,\beta}\!\left(\frac{X(1+\log L)}{N L^2}\right)=O_{C,\beta}(H/L^2).
\]
This bounds each endpoint and sign and hence their literal signed difference. For nonempty native bands one can take \(g=1\), \((s,t)\equiv(11,8)\bmod216\), \(X/16<A<X/8\), a primitive annulus with both phase marks as in #3015. There \(\sqrt{A R_i}\gg_C X\) at both endpoints, so \(N=X/(256B)\) lies inside their exact plateau. [Native annulus and phase setup](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

The discrete convention remains closed upper disk minus closed lower disk. A possible integral equality atom costs \(O_\epsilon(X^\epsilon)\) once in the full signed physical count. Neither the original optional signs nor a projection term is used to assign that atom to an individual mode. The other projections and the critical Boolean result remain open.
