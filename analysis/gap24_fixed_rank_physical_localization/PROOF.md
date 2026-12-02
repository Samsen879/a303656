# Physical two-sided localization at rank three and fixed higher rank

Fix \(H=CX^{2/3}\), \(B=H/\log\log X\), \(L=1+\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), and a fixed \(0<\sigma<2/3\). Use the original determinant bulk \(a_0\le Z-H\), every real \(Z\in[X/3,X]\), the phases \(73,181\bmod216\) separately, and the literal window \((Z,Z+H]\). Let \(D>1\) be squarefree of rank \(k=\omega(D)\), with all its primes split and at most \(v\), and \(D\le X^\sigma\). The spectrum is the complete set of original reduced harmonics \(u/(108D)\), \((u,D)=1\), with both signs summed. [Rank-two physical localization, exact #3076 head](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a)

**Theorem.** The signed contribution at \(D\), in the original Brun coefficient system, is
\[
 \ll_{C,\beta,\sigma}
    (1+k)\left(\frac{280}{27}\,e^{88/7}\right)^k
         \frac{H(1+\log L)}{LD}.
 \tag{1}
\]
In particular rank three is covered with no extra product cutoff beyond the three individual primes at most \(v\), by taking \(\sigma=3\beta\). The bound can be summed over distinct denominators. At any fixed rank, take one prime in a single \(X^b\)-scale dyad, \(0<b<\beta\), and let the other eligible primes vary, retaining \(D\le X^\sigma\). If several primes of one denominator lie in the dyad, count it only once. The reciprocal sum is \(O_{k,b,\beta}((1+\log L)^{k-1}/L)\), giving \(O_{C,k,b,\beta,\sigma}(H(1+\log L)^k/L^2)=o(H/\log v)\). The theorem concerns the full two-sided spectrum and the stated bulk rows.

## Extraction in the original bins

The original bins are \(I_j=\{p\equiv1\bmod4:v^{2^{-j-1}}<p\le v^{2^{-j}}\}\) with odd cutoff \(m_j=13+2j\). Write \(e_a\) for an elementary symmetric polynomial and
\[
 U_j=\sum_{a<m_j}(-1)^a e_a,\quad V_j=e_{m_j},\qquad
 \mathcal L=\prod_j U_j-\sum_j V_j\prod_{i\ne j}U_i .
\]
This is the coefficient system of #2276. For each row evaluate the unmarked variables at \(t_\pi=y(\pi)R_\pi(A)/\pi\), with \(y(\pi)=(\pi+1)/(2\pi-1)\) and the true local root count of \(m(j)(m(j)+24)\) along the determinant line. The coefficient of the marked monomial \(D\) is then the exact signed optional factor \(P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{\pi\mid f}t_\pi\). If \(s_j=|D\cap I_j|\), the coefficients in the two bin factors are
\[
 U_j^{(s_j)}=(-1)^{s_j}\sum_{a<m_j-s_j}(-1)^a e_a(t),\qquad
 V_j^{(s_j)}=e_{m_j-s_j}(t).
\]
An empty sum is zero, \(e_0=1\), and \(e_a=0\) for negative \(a\). In particular when a bin is marked at its cap, only its \(V_j\) term survives. Marking more primes than its cap makes the entire coefficient zero. The original correction \(-\sum_j V_j\prod_{i\ne j}U_i\) still contributes with its original sign after extraction. [Original Brun construction, Section 4](https://raw.githubusercontent.com/Samsen879/a303656/refs/heads/research/web4-o4-gap24-boolean-two-thirds/analysis/web4-o4-gap24-boolean-two-thirds/O4_round4_proof.md) · [Two-variable signed extraction predecessor](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d)

Let \(Q_j=\prod_{\pi\in I_j\setminus D}(1-t_\pi)\). The original bin bound \(\sum_{\pi\in I_j}2/\pi\le3\) and \(y(\pi)\le2/3,\ R_\pi\le4\) give \(\sum t_\pi\le4\), \(t_\pi\le8/15\), and \(Q_j\ge e^{-60/7}\). At unmarked bins let \(E_j=e^{60/7}4^{m_j}/m_j!\). The Bonferroni remainder from the even truncation gives \(|U_j^{(0)}|\le (1+E_j)Q_j\) and \(|V_j^{(0)}|\le E_j Q_j\). Here \(\sum_j E_j<\infty\). At a marked bin, both magnitudes are at most \(e^4\), since even the total elementary symmetric mass is bounded by \(\prod_\pi(1+t_\pi)\le e^4\). Thus each is bounded by \(KQ_j\), \(K=e^{88/7}\), uniformly in how many marks lie in the bin. In the product and the one-correction sum, there are at most \(k\) marked bins. The correction over an unmarked bin costs at most the summable \(\sum_j E_j\), and that over marked bins costs at most \(k\) times the same product allowance. Consequently
\[
 |P_D(A)|\ll (1+k)K^k
              \prod_{\pi\le v,\ \pi\equiv1(4),\ \pi\nmid D}(1-t_\pi).
\]
For a native top \(A=s^2+t^2\), primes outside \(A(gA-n)(gA+n)\), \(n=6/g\), have \(R_\pi=4\) and \(t_\pi\ge2/\pi\). The exceptional integer is nonzero and \(O_C(X^3)\). The split-prime Mertens product as in #3032 therefore charges \(O_{C,\beta}((1+\log L)/L)\), times \(\prod_{\pi\mid D}(1-2/\pi)^{-1}\) for marked primes removed from it. Multiplying by \(y(D)\) pays at most \(\prod_{\pi\mid D}(10/9)\) for that removal. Hence
\[
 |y(D)P_D(A)|\ll_{C,\beta}
       (1+k)(10K/9)^k(1+\log L)/L .
 \tag{2}
\]

## Exact zero and physical localization

Use \(x=(sc+tb)/A,\ a_0=g^2A+n^2/A-12,\ m(j)=a_0+A(x+j)^2\). For \(\ell\mid D\), let \(r=D/\ell\). Its actual projected period is \(108r\), with marks modulo that period retaining the phase and \(r\mid m(j)(m(j)+24)\). The original coefficient is
\(\mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell}R_\pi(A)/\pi\). Indeed original harmonics lift as \(d=Df,\ h=uf\), and \(u=\ell u'\) in this Möbius term. At either literal endpoint \(Y_i\) put \(R_i=Y_i-a_0,\ F_i=\sqrt{R_i/A}\), \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\), and \(f_i={\bf1}_{[-F_i,F_i]}*J_{\lambda_i}\) with the original signed kernel. Periodizing \(f_i\) on a mark converts the complete two-sided nonzero sum to the physical shifts minus \(2F_i/(108r)\). If \(K_\alpha\) is the number of phase marks modulo 108, CRT gives \(K_\alpha\prod_{\pi\mid r}R_\pi(A)\) projected marks. Multiplying by the omitted lifts makes the signed mean at each fixed row and endpoint proportional to
\[
 \frac{K_\alpha}{108D}\prod_{\pi\mid D}R_\pi(A)
                       \sum_{\ell\mid D}\mu(\ell)=0.
\]
This is exact for every nonempty rank, including when any gate is empty, and retains its own \(F_i\) at each endpoint. The upper periodization then subtracts the lower one with the two literal profiles. [Original projection normalization](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) · [Literal endpoint kernel](https://github.com/Samsen879/a303656/pull/2353/files)

The original kernel \(J_\lambda=(2D_{16\lambda}-D_{8\lambda})\operatorname{sinc}^8(\lambda\,\cdot)\) has mass one and absolute tail \(O((1+\lambda w)^{-9})\) beyond distance \(w\), where \(D_t(u)=t\operatorname{sinc}^2(tu)\). As in #3076, for \(w=||x+j|-F_i|\) the physical displacement \(d_i=|m(j)-Y_i|\) is at most \(B(2\lambda_i w+(\lambda_i w)^2)\). After the exact zero cancellation, bound the physical difference by
\[
 |f_1(x+j)-f_0(x+j)|
 \ll {\bf1}_{\{Z<m(j)\le Z+H\}}
       +\sum_i(1+|m(j)-Y_i|/B)^{-9/2}.
 \tag{3}
\]
The two closed disks give the precise half-open physical window, even at an equality point. Using (3) at the projected marks retains the actual surviving divisibility in all three terms. [Rank-two localization and tails](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a)

## The surviving-form factor and its rank dependence

A projected row and shift maps injectively to the ordered signed representation pair of \(m,m+24\), as in #3076. For \(r\mid D\) of rank \(h\), each surviving prime chooses exactly one norm, since it does not divide 24. For each assignment \(r=ab\), one CRT class \(m=m_0+rz\), \(0\le m_0<r\), gives the divided forms \(bz+m_0/a\) and \(az+(m_0+24)/b\). They are primitive and the resultant and discriminant remain \(24\) and \(24^2\) regardless of \(h\). Reintroducing all split primes into the two representation functions costs at most \(2^h\).

For a physical interval near \(X\) of length \(Y\ge B\), the progression starts at size \(x_1\asymp X/r\) and has length \(\gg B/r\). The divided polynomial height is \(O(r)\). Choose Nair–Tenenbaum parameters with \(0<\delta\le1\), \(\delta\sigma<1-\sigma\) and \(16\varepsilon<(2/3-\sigma)/(1-\sigma)\), with its usual \(\varepsilon<1/32\). The strict inequalities ensure the height and interval-length conditions uniformly for \(r\le X^\sigma\). Both harmonic weight factors are \(O(\log x_1)\), since each linear primitive form has at most one root per prime power. The product sieve factor differs from the fixed-resultant \(r=1\) factor only at primes dividing \(r\), with correction at most \(\prod_{\pi\mid r}(\pi-1)/(\pi-2)\le(4/3)^h\). Thus summing \(2^h\) assignments and the factor for reintroducing the primes gives
\[
 \sum_{\substack{m\in I\\ r\mid m(m+24)}}r_2(m)r_2(m+24)
     \ll_{C,\sigma}(16/3)^h\,Y/r .
 \tag{4}
\]
The constant is uniform because the Nair–Tenenbaum discriminant parameter is fixed, the two weights are fixed, and the chosen length and height parameters depend only on \(\sigma\). [Fixed-resultant progression predecessor](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) · [Nair–Tenenbaum, Theorem 1 and Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

The sharp window in (3) costs (4) with \(Y=H\). Each nearby tail uses \(Y\asymp 2^j B\) and a weight \(O(2^{-9j/2})\), giving \(O((16/3)^h B/r)\). For displacement \(>X/100\), the same ungated divisor estimate as #3076 costs \(O_\epsilon(X^{1+\epsilon}(B/X)^{9/2})=O(B/r)\), since \(r\le X^\sigma\), \(\sigma<2/3\). The omitted-prime factor in the coefficient is at most \(4^{k-h}r/D\). After the exact zero cancellation, absolute values and (4) yield a projection allowance with factor \((16/3)^h 4^{k-h}\). Its sum over the \(2^k\) projections is \((28/3)^k\) by the binomial identity. Combining with (2) proves (1). The marked-bin bound and surviving-gate bound thus both have explicit rank costs. Summing over fixed ranks and reciprocal-mass families as stated leaves the full Boolean target open.

The replay checks the coefficient of three marked primes in the actual original bins by finite differences of the unextracted polynomial and by the explicit marked-bin formula. It includes distinct multi-bin and same-bin configurations, a literal cap correction, native rank-three surviving forms, all eight signed zero-mode terms, and both equality atoms. One frequency sign or a clipped band does not enter this argument.
