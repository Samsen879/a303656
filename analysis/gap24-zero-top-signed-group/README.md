# Gap-24 zero-top-positive words with one or two outside negative primes

Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d. The following drafts were read at immutable heads. #3567 is used only to locate its earlier payment. This proof uses no two-form correlation estimate.

- [#3539, 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)
- [#3546, 9b8df23f62a2b172e35c97fa64afad0a18fb6490](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md)
- [#3555, 3aed8070832c5965667485c36eb87c009539628b](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md)
- [#3567, acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58](https://github.com/Samsen879/a303656/blob/acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58/analysis/gap24-positive-dyad-low-pool/README.md)

## Selected words and result

Let \(v=\lfloor X^{1/128}\rfloor\), \(\ell=1+\operatorname{bitlength}(v)\), \(B_{\log}=\ell^7\), \(D=v^{29}\). Let \(p_0=p(v)\) be the exact #3555 prefix bound, put \(L=\{p\le p_0:p\equiv1\bmod4\}\), and put \(P_L=\prod_{p\in L}p\). Thus \(P_L\le 2(\ell-1)\). Define the integer cutoffs
\[
 R=\lfloor\ell^6/2\rfloor,\qquad Y_1=\ell(1+\operatorname{bitlength}(\ell)),
 \qquad Y_2=\ell^2.
\]
Let \(\mathscr S\) consist of singleton sets \(S=\{q\}\) with \(Y_1\le q\le R\), and two-element sets \(S=\{q,r\}\) with \(q,r\ge Y_2,\ qr\le R\), all primes split. For sufficiently large \(X\) these primes are outside \(L\), below \(v\), and below the top dyad \((v/2,v]\).

For each \(S\in\mathscr S\), include **all** original words that take the negative direction at every prime in \(S\), allow any of the three directions \(A,\Pi^+,\Pi^-\) independently on \(L\), and take constants elsewhere. Keep \(I_{216}\). Equivalently \(a,b_L\) are disjoint products of primes of \(L\), and \(b=b_L\prod_{q\in S}q\) is the full negative support. Every such word has \(ab\le P_L R\le B_{\log}<D\). Thus the original support cutoff and the low-pool cutoff leave the prefix sum intact.

For \(H=CX^{2/3},T=X/H,\delta=\epsilon/T\), \(C>0,0<\epsilon\le1/100\) fixed, the resulting real-discrete open-band net obeys
\[
 \mathcal D_{\alpha,\mathscr S}(X,Z)
   \ge -O_{C,\epsilon}\!\left(\frac{Ha_v}{1+\log\ell}\right)
 \tag{1}
\]
for every sufficiently large real \(X\), every real \(Z\in[X/3,X]\), separately for \(\alpha=73,181\bmod216\). The endpoint multiplier is the original four-disk factor times \(b_{R(Z+H)}(t)-b_{R(Z)}(t)\), where in this expression \(R(Y)=\operatorname{arcosh}(1+Y/12)\). The band is \(X^{1/6}<t<X^{3/8}\), with the same endpoint atom allocation as #3539.

The words are disjoint from the prefix-only #3555 payment and from the #3546 high tail. They have zero top-dyad positive primes. Arbitrarily many choices of the two outside primes occur, even with \(a=1\), since the classical prime number theorem in the fixed progression \(1\bmod4\) gives an increasing number of split primes in \([\ell^2,2\ell^2]\). The proof below gives nonzero original coefficients for all those size-two supports. The role of the prime number theorem is only to exhibit the size of this family.

## 1. Alternating derivatives in deep boxes

Write \(x_q=2/q\) for the background point of the original \(W_v\), \(U_j=\sum_{i=0}^{K_j}(-1)^i e_i\) and \(V_j=e_{K_j+1}\), with \(K_j=12+2j\). Thus \(a_v=W_v(x)\). The #3539 box bounds are \(\sum x_q<3\) in every box, \(U_j(x)\ge e^{-5}\), and \(\sum_j V_j(x)/U_j(x)<1/2\).

Here is the reusable derivative assertion. For any fixed \(k\), if \(1\le |S|\le k\) and the minimum index of its marked boxes tends to infinity, then
\[
 c_S=\frac{(-1)^{|S|}\partial_S W_v(x)}{a_v}
      \asymp_k 1,\qquad c_S>0
 \tag{2}
\]
uniformly once the minimum index is sufficiently large. To prove it, let \(h_j\) be the number of marks in box \(j\). Delete these variables and take the new alternating cutoff \(K_j-h_j\) to obtain \(\widetilde U_j\). Put \(\widetilde V_j=e_{K_j+1-h_j}\) on the unmarked variables. Differentiation box by box gives the exact identity
\[
 (-1)^{|S|}\partial_S W_v
   =\prod_j\widetilde U_j\left(
                1-\sum_j(-1)^{h_j}\widetilde V_j/\widetilde U_j\right).
\]
Bonferroni bounds each modified \(U\) below by its full product minus \(3^{K_j+1-h_j}/(K_j+1-h_j)!\), hence by \(e^{-5}/2\) in marked boxes. Each altered overflow ratio is \(o(1)\) uniformly. The unchanged ratios sum to less than \(1/2\), and there are at most \(k\) marked boxes. The bracket is bounded above and below by positive fixed constants. The altered \(U\) factors lie between \(e^{-5}/2\) and \(e^3\). Compare with \(a_v=\prod U_j(1-\sum V_j/U_j)\) to prove (2). In the present application \(k=2\) and all marks are at most \(\ell^6/2\), so their minimum box index tends to infinity by the definition of the dyadic-exponent boxes.

## 2. Exact grouping and the one-sided price

Every box meeting \(L\) has zero overflow and its full finite product, by the exact #3555 selector. Therefore
\[
 W_v(X_\bullet)=\prod_{p\in L}(1-X_p)\,\widetilde W_v(X_{\bullet\notin L})
\]
as polynomials. Set \(\mathcal A_L=\prod_{p\in L}(1-2/p)^{-1}\), \(r_p(M)=1-y_pD_p(M)\), and \(g_q(M)=-y_qk^-_q(M)\). Group all three original choices on \(L\) before any upper bound. On an original determinant-24 matrix the normalized signed source of the selected projection is **exactly**
\[
 F(M)=\mathcal A_L\prod_{p\in L}r_p(M)
             \sum_{S\in\mathscr S} c_S\prod_{q\in S}g_q(M).
 \tag{3}
\]
This follows by extracting the original Taylor coefficients \(B_d=y(d)\partial_d W_v(x)\). The factorization handles every prefix choice, and differentiation of the quotient at a marked outside set multiplies \(\partial_S W_v(x)\) by \(\mathcal A_L\). The signs in (2) enter the definition of \(g_q\). Formula (3) retains the signed Brun polynomial. Also \(0<r_p\le1\) and \(\mathcal A_L\ll1+\log p_0\ll1+\log\ell\) by the split reciprocal-prime estimate of #3546.

There are three exact local states. For \(S_q=0\), \(0<g_q\ll q^{-2}\). For \(S_q=1\), \(g_q<0\) with \(|g_q|\le 1/q\). For \(S_q=2\), \(0<g_q\le1\). The adverse state \(1\) forces \(q\mid m(m+24)\), and state \(2\) forces \(q^2\mid m(m+24)\), using the full negative normalizer direction. On the support of the literal smoothed window \(m\asymp X\). For split primes \(q\ge Y\) let \(E(Y)\) be the sum of adverse magnitudes and \(J(Y)\) the sum of all magnitudes, restricted if desired to \(q\le R\). Elementary prime-factor counting gives
\[
 E(Y)\ll\frac{\log X}{Y\log Y},\qquad
 J(Y)\ll1+\frac{\log X}{\log Y}.
\]
For \(E\), each prime contributes \(1/q\le1/Y\) and their product divides \(m(m+24)\). The same prime count, the bound \(g_q\le1\) at state 2, and the convergent \(q^{-2}\) contribution at state 0 give \(J\).

By positivity of \(c_S\), a negative pair has an adverse factor. Dropping the cap \(qr\le R\) only in bounding this adverse mass, (3) gives
\[
 F(M)\ge -O\!\left(\mathcal A_L\,[E(Y_1)+E(Y_2)J(Y_2)]\right)
       \ge -O\bigl((1+\log\ell)^{-1}\bigr).
\]
The last step uses \(\ell\asymp\log X\), \(Y_1\asymp\ell(1+\log\ell)\), \(Y_2=\ell^2\). This is a pointwise one-sided estimate. The positive square-normalizer contributions may be larger.

## 3. From the exact geometry to the exact band

The original spatial kernel is nonnegative and supported on \(m\asymp X\). Its original real endpoints and full four-disk smoothing remain in place. The unweighted count for this kernel is \(O_{C,\epsilon}(H)\) uniformly in \(Z\), as in fixed #3555. Applying the preceding pointwise lower bound with the literal phase gate gives the geometric version of (1).

The identical selected-word projection is used in pretrace. The constant term is zero because every selected word has at least one active negative prime. The #3539 coset expansion and wordwise continuous estimates bound the other parts of any such word selection by fixed power savings relative to \(H\). In particular the weakest far margin is \(1/384\); the lower endpoint atom stays in the middle and the upper endpoint atom stays in the far part. Together with \(a_v\gg(1+\log v)^{-1}\) from fixed #3546, these errors are \(o(Ha_v/(1+\log\ell))\). Subtracting them proves (1) for the real discrete sum, with exact merging at equal eigenvalues. No spectral sign per eigenvalue is asserted.

The payment covers arbitrary prefix positive and negative choices in this one family. It leaves open the other zero-top-positive words and the unrestricted one-to-four top-positive pool, apart from separate prior payments. It gives no all-pool Boolean conclusion.

## Replay

Run python3 -I -B replay.py. The script verifies the exact all-prefix regrouping and the high singleton and pair signs in an original Brun instance. It constructs both signs after grouping for actual determinant-24 matrices in phases 73 and 181, with a legal fractional real start and both literal physical radii. The finite controls neither estimate Maass atoms nor supply a numeric threshold for (1).
