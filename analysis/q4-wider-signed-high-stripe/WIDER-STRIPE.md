# Q4 d=65. A wider signed high-mask stripe

Fix the actual two nearby aliases of [HIGH-MASK.md](../q4-high-mask-increment/HIGH-MASK.md), at frozen [Samsen879/a303656 commit 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d). Thus \(S=sQ,\ S'=sQ'\), with \(Q,Q'\asymp P^2\) coprime and \(s\) the full fixed shared period. This includes the original \(p^2/p\) translated block, phases \(73,181\), both shifted \(59\)-adic layers, and the two genuine neighborhoods centered using \(53/77\). Write \(D_\times=QQ'\) and \(E=Q'\overline{Q'}\bmod D_\times\). The old high family is \(\ell_{r,j}=r+jE\bmod D_\times\), \(1\le r\le R_*\asymp T\), \(1\le j\le L_*\asymp T/A\). Here \(T\asymp X^{4/5}\), \(P\asymp X^{47/80}\), \(A\asymp X^{7/80}\). Every centered \(\ell_{r,j}\) is above \(X^{23/20}\). Let \(\mathcal V_i\) be the genuine near-pair area in neighborhood \(i\).

For any interval \(J\subset[1,L_*]\) of \(B\) consecutive integers, denote by \(\mathcal C_i(J)\) the signed contribution of these modes to the exact complementary sum of HIGH-MASK.md, restoring any previously excluded modes in \(J\) if applicable. If **either** \(Q\) or \(Q'\) is squarefree, then, for every \(\epsilon>0\),
\[
 |\mathcal C_i(J)|
 \ll_{s,\epsilon} X^\epsilon \mathcal V_i
       \left(\sum_{z\ {\rm hard}}\! |G(z)|\right)
       \bigl(T\sqrt{B}+B\sqrt{TP}\bigr). \tag{1}
\]
The signed endpoint factor \(G(z)=a(z)b_{h_L}(z)\overline{a'(z)b'_{h_R}(z)}\) is the original one, including the forward-right sign. The formula holds separately in the two original neighborhoods, including for any clipping of the original hard \(q\) prefix. No gate on an arithmetic time replaces that hard physical prefix.

Take now the disjoint increment
\[
 J=\{\lfloor X^{2/5}\rfloor+1,\ldots,\lfloor X^{9/20}\rfloor\}.
\]
It lies inside the genuine high family for large \(X\), since \(9/20<57/80\). In (1) the diagonal contributes \(X^{-3/20}\) relative to \(P^2\), and the off-diagonal contributes \(X^{-1/32}\). Therefore the new signed increment is
\[
 O_{s,\epsilon}\bigl(\omega^4 T P^2\mathcal V_i X^{-1/32+\epsilon}\bigr).
\]
More generally, for \(B\le X^\lambda\) the ratios of the two terms in (1) to \(P^2\) are \(O(X^{\lambda/2-3/8})\) and \(O(X^{\lambda-77/160})\). The proof thus gives a power saving for every fixed \(\lambda<77/160\). This threshold is the limit of the two terms in (1) for a stripe of length \(X^\lambda\). The untouched high modes and the wider signed aggregate remain open.

## Keep both times before taking the second moment

Fix an actual \(z\) in the hard prefix and an actual near pair \((t,t')\in\mathcal P_{i;\tau,\tau'}\) on the exact rounded masks, with \(t\equiv\tau,\ t'\equiv\tau'\pmod s\). Expand its contribution to \(D_\times\widehat\chi_{i;\tau,\tau'}\) as in HIGH-MASK.md. Put \(v=r+j\), \(w_L=z-v\), \(w_R=z-r\). With the previous private shifts and signs \(\beta_1,\beta_2,c_0\), define
\[
 f_1(w)=1_{(\beta_1+w,Q)=1}\,
        e_Q(\overline{Q'}c_0\,\overline{\beta_1+w}),\qquad
 f_2(w)=1_{(\beta_2+w,Q')=1}\,
        e_{Q'}(\overline Q c_0\,\overline{\beta_2+w}).
\]
At a veto the function is zero. Here \(c_0\) keeps \(+h_L,-h_R\) on the two original lattices. CRT and the exact two-time identity give the product \(F(v)H(r)\), where
\[
 F(v)=f_1(z-v)e(-v t/S)e_s(-\overline Q\,\tau(z-v)),\qquad
 H(r)=f_2(z-r)e(r t'/S')e_s(\overline{Q'}\,\tau'(z-r)).
\]
The only outside multipliers are the original \(G(z)\) and the fixed exact shared Fourier multiplier \(\mathcal S_{\tau,\tau'}\). This is termwise on the full shared lattices. Expanding \(\widehat\chi\) has kept the rounded intervals and their literal ends. In particular the two shared characters have the actual distinct arguments \(w_L,w_R\). No area approximation is used in the signed bound.

Suppose \(Q\) is squarefree. Cauchy over \(r\), using \(|H(r)|\le1\), bounds the square of the two-variable sum by
\[
 R_* \sum_{1\le r\le R_*}\left|\sum_{j\in J}F(r+j)\right|^2.
\]
The diagonal inside the second moment is at most \(R_*B\). For \(j_2>j_1\), put \(h=j_2-j_1\), \(x=\beta_1+z-r-j_1\bmod Q\), and \(c_1=\overline{Q'}c_0\bmod Q\), a unit. In \(F(r+j_1)\overline{F(r+j_2)}\) the real and shared linear twists give a constant of modulus one. The remaining phase, on its exact original double unit gate, is
\[
 e_Q\bigl(c_1(\bar x-\overline{x-h})\bigr).
\]
Complete in the \(r\)-interval. For a prime \(p_0\mid Q\) with \(p_0\nmid h\), this is a rational additive phase with two distinct simple poles and unit residues, also after each linear completion twist. The usual rational additive Weil bound used in TRACE-CORRELATION.md is \(O(\sqrt{p_0})\). If \(p_0\mid h\), the rational part cancels and the original gate remains, so use the bound \(p_0\). With the normalized Fourier \(\ell^1\) norm of the literal consecutive interval \(O(\log(2Q))\), CRT gives the uniform estimate
\[
 \left|\sum_{1\le r\le R_*}F(r+j_1)\overline{F(r+j_2)}\right|
 \ll_\epsilon \sqrt Q\,X^\epsilon \sqrt{(h,Q)}.
\]
The completion applies since \(R_*\ll T\ll Q\). The genuine difference count obeys
\[
 \sum_{1\le h<B}\sqrt{(h,Q)}
 \le \sum_{d\mid Q}\sqrt d\,\lfloor(B-1)/d\rfloor
 \le B\sum_{d\mid Q}d^{-1/2}
 \ll_\epsilon B X^\epsilon .
\]
Each \(h\) has \(B-h\) ordered increasing pairs. With both directions included the second moment is \(O_\epsilon(TB+P B^2 X^\epsilon)\). This yields \(O_\epsilon(X^\epsilon(T\sqrt B+B\sqrt{TP}))\) for the signed inner sum. This uses the surviving private-unit phase on the left. The full right factor stays in the exact identity and only its magnitude is used in Cauchy.

If \(Q'\) is the squarefree side, first reindex \(v=r+j\) and take Cauchy over the union of its possible values, of length at most \(R_*+B\ll T\). For a pair \(j_1,j_2\), the off-diagonal \(v\)-sum is now on the exact interval
\[
 [\,1+\max(j_1,j_2),\ R_*+\min(j_1,j_2)\,]\cap\mathbb Z.
\]
An empty intersection contributes zero. The signed right correlation has the same prime-local bound on \(Q'\) on this clipped interval. The diagonal is again at most \(R_*B\). This proves the claimed bound with the identical two-time weight and either squarefree side, retaining all common and unequal powers.

Finally, sum over the actual pairs and full shared residue classes. Their total count is \(O_s(\mathcal V_i)\), by the exact lattice count in TRACE-CORRELATION.md. The full shared factors have \(O_s(1)\) magnitude. Sum the bounds over the literal hard \(z\) with its original \(G(z)\), giving (1). The exponent comparison uses \(T/P^2\asymp X^{-3/8}\) and \(\sqrt{TP}/P^2\asymp X^{-77/160}\). The prior bound via summation in \(r\) at fixed \(j\) reached \(\lambda<137/320\). Here \(9/20>137/320\), so the increment extends the range of that argument.

## Cost of a squareful private part

The same estimate retains a modest private prime-power part. If the completed side has \(Q=Q_1Q_2\), where \(Q_2=\prod_{p_0^a\parallel Q,\ a\ge2}p_0^a\) and \(Q_1\) is the product of its other primes, keep the full local modulus at every prime. The trivial complete bound on \(Q_2\) and the same Weil argument on \(Q_1\) multiply the off-diagonal estimate by \(Q_2^{1/2}\), with the gcd factor now \(\sqrt{(h,Q_1)}\). Thus the second term of (1) becomes \(Q_2^{1/4} B\sqrt{TP}\), and the diagonal is unchanged. At \(B\le X^{9/20}\), a private power part \(Q_2\le X^\rho\) for fixed \(\rho<1/8\) still gives an off-diagonal saving \(X^{-1/32+\rho/4+\epsilon}\). The reverse Cauchy argument gives the identical option on \(Q'\). This is a conditional bound on the size of the squareful private part. It imposes no change to the shared period \(s\).

## Exact replay

Run `python3 -IB check_wider_stripe.py` with the prior `q4-high-mask-increment` package as a sibling. The script inserts the new checks into the pinned native replay, and reads the fixture from the prior directory without editing it. It checks the new high stripe, split arithmetic times and doubled unit gates, the exact signed difference phase, and the reverse Cauchy hard interval at true native times and in both original windows. The native fixtures have large actual composite periods. The rational Weil step and its squarefree-private scope are analytic.
