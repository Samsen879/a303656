# Gap-24 without the top-subdyad tag

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The fixed unmerged inputs are [#3539 original words and subtraction](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md), [#3546 low-pool cutoff](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md), and [#3555 exact prefix](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md). The joint bound uses [Nair–Tenenbaum, Acta Math. 180 (1998), Corollary 3](https://www.researchgate.net/publication/226736759_Short_sums_of_certain_arithmetic_functions) with the fixed-resultant quotient and half tilt verified in the earlier signed two-tag note. [Fixed-modulus prime estimates](https://dlmf.nist.gov/27.11) are used for Euler products and prime counts.

## Selection and conclusions

Fix \(C>0\) and \(0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(\ell=1+\operatorname{bitlength}(v)\). Let \(p_0=p(v)\) be the largest prime of the exact #3555 prefix. Use one original full negative direction \(b=r\), no positive prime in either \((v/2,v]\) or the previously paid \(\mathcal J=(v/4,v/2]\), and at least one positive prime in the original third box \(\mathcal B_2=(v^{1/8},v^{1/4}]\). Allow every other original positive choice. Keep \(I_{216}\). This is the residual with the first tag removed from the previous two-tag projection, with the already-paid tagged words excluded.

For the moving range \(\mathcal R_v=\{r\equiv1\bmod4:p_0/2<r\le p_0\}\), one obtains
\[
\boxed{\quad |\mathcal D_{\alpha,\mathcal R_v}(X,Z)|
     \ll_{C,\epsilon} \frac{Ha_v}{p_0(1+\log p_0)}=o(Ha_v).\quad}
\]
For an individual \(r\) in this range the bound is \(O_{C,\epsilon}(Ha_v/r^2)\). The range grows since \(p_0\to\infty\) and the fixed-progression prime number theorem applies. This uses an exact-prefix negative direction, not an exterior negative. The \(\mathcal B_2\) tag ensures that this family is disjoint from the earlier prefix-only and zero-top-prefix projections, as well as the former positive selections restricted to the first two boxes and the prefix. The empty two top subdyads keep the earlier marked slices and the two-tag payment disjoint.

Every assertion about a window holds for all sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and each original phase \(73,181\bmod216\). The discrete contribution is on \(X^{1/6}<t<X^{3/8}\), with eigenspaces merged and with the original multiplier \(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\), \(R(y)=\operatorname{arcosh}(1+y/12)\).

For fixed \(r=13\) there is an exact signed centering identity. Its local mean in the joint divisor-density calculation is zero, and its absolute local mass is strictly positive. The positive tilted Nair–Tenenbaum bound used by the preceding method has a specific contribution of size \(\asymp Ha_v\) for this fixed direction, uniformly in real starts and the two phases. This is a scale obstruction for that upper-bound expression, not a lower bound on the actual signed or absolute geometric sum. The fixed-\(r\) little-oh estimate remains unproved.

## 1. Moving exact-prefix negative direction

Every \(r\) of the exact prefix lies in a box in which the truncation is an exact product and the overflow vanishes. Consequently \(W_v=(1-x_r)\widetilde W_r\) exactly, so \(-\partial_rW_v=\widetilde W_r\). Remove \(r\) from the free positive list. Retain its signed factor \(g_r=-y_r k^-_r\); in the rest of its box the exact product remains. The signed projection is \(\widetilde W_r\) evaluated at the actual \(w_p=x_p+y_pk_p^+\) except on the two top subdyads, where it stays at \(x_p=2/p\). The box-2 condition is the difference between using \(w\) and \(x\) there. Telescoping that difference gives a single distinguished \(q\in\mathcal B_2\) with coefficient \(z_q=y_qk_q^+\) and a literal derivative. Every surviving coefficient is the original \(B_{ab}\).

In all untouched boxes, expand only after the exact signed recombination, using
\[
 |U_j(w)|+V_j(w)\le\prod_{p\in\mathcal B_j}|1-w_p|+2e_{K_j+1}(w),
\qquad
 |1-w_p|\le2^{-1_{p\mid m(m+24)}} .
\]
The first inequality follows by assigning higher-degree terms of the full product to their first \(K_j+1\) occupied indices, using \(0\le w_p\le2\). In the box containing \(r\) one may use the exact product directly with only \(r\) removed. Boxes 0 and 2 can be bounded by their elementary sums. In each expansion term, omit these boxes and any box where an elementary tail was chosen from the split-prime half-tilt in the joint progression lemma. Omit \(r\) itself as well, since it can be forced by the full negative kernel. All forcings are then outside the tilted set.

The fixed resultant of the quotient forms is \(216\cdot24\), and the preceding tilted progressing bound applies with the original physical interval. The sieve cost is \(O(1/(1+\log v))\) times a fixed factor per omitted box, and \(e^{O(1/r)}\) for removing \(r\). The elementary tails sum absolutely across boxes by \(\prod_j(1+2e^3 15^{K_j+1}/(K_j+1)!)<\infty\). With the two roots and divisor extraction, the tag costs \(6/q\) and the mandatory negative direction \(17/r^2\), including its square term. The tag sum on the whole third box is \(O(1)\). Forced products are at most \(r^2v^{30}\le D^2\), even in the upper-bound terms with several tails. The geometric mass therefore has upper bound
\[
 \ll_{C,\epsilon}\frac H{1+\log v}
             \sum_{r\in\mathcal R_v}\frac1{r^2}
 \ll_{C,\epsilon}\frac{Ha_v}{p_0(1+\log p_0)} .
\]
Here \(a_v\asymp(1+\log v)^{-1}\): at background \(0<x_p<1\), \(U_j(x)\) lies between the full product of \(1-x_p\) and that product plus \(e_{K_j+1}(x)\); the relative tails are summable by \(U_j^{\rm full}\ge e^{-5}\) and \(\sum_{\mathcal B_j}x_p<3\). The positive factor \(1-\sum V_j/U_j\) stays bounded below by the pinned bound. Fixed-modulus Mertens gives the order. The one-prime version follows by keeping a single summand.

The constant spectrum is zero since each selected word has a full negative direction. The #3539 wordwise absolute bounds for the other spectral pieces have fixed power savings relative to \(H\), including the \(1/384\) far margin, which absorb the reciprocal-polylogarithmic rate. The lower band atom is included in the middle piece and the upper in the far piece. Subtracting them on the same projection gives the stated open-band bound with both literal ends.

## 2. Exact fixed-prime norm centering

For fixed split \(r\) in the exact prefix, in particular \(r=13\), the native matrix corresponds bijectively to Gaussian vectors \((x,z)\), \((u,v)\) of norms \(m,m+24\), by
\[
(a,b,c,d)=(x+u,z+v,z-v,u-x).
\]
The phase is exactly the condition on \(m\bmod216\); the global negative sign is counted with its original multiplicity. The two choices of isotropic line for each vector give the four original incidences. For fixed norms, the Gaussian unit choices and the allocations of each split prime between its two conjugates parametrize the representations independently. At any split prime \(r\) dividing one norm to exponent \(e\ge1\), exactly two of the \(e+1\) allocations give \(S_r=1\), and the remaining \(e-1\) give \(S_r=2\). At \(e=0\) the state is zero. Incidences at other split primes depend on their own allocations, not on \(r\)'s. The factors \(g_j\) of the full negative direction in the three states are exactly
\[
g_0=a_r=\frac{2y_r}{r(r-1)},\qquad
g_1=a_r-\frac{y_r}{r-1},\qquad
g_2=a_r-\frac{2y_r}{r-1}+y_r .
\]

Let \(A_r(m)\) denote the exact average of the positive tagged polynomial \(\widetilde W_r\) over all other local allocations at fixed \(m,m+24\). This includes its signed overflow and every cut, and can have either sign. Set it to zero if one norm is not represented. Put \(f_2(n)=r_2(n)/4\) and define, in the following identities only, a quotient term to be zero when its divisibility condition fails. The exact geometric coefficient at \(m\), before the common physical kernel, is
\[
\begin{split}
16 A_r(m)\bigg[&
a_r f_2(m)f_2(m+24)\\
&-\frac{2y_r}{r-1}\bigl(
  1_{r\mid m}f_2(m/r)f_2(m+24)
 +1_{r\mid m+24}f_2(m)f_2((m+24)/r)\bigr)\\
&+y_r\bigl(
 1_{r^2\mid m}f_2(m/r^2)f_2(m+24)
 +1_{r^2\mid m+24}f_2(m)f_2((m+24)/r^2)\bigr)\bigg].
\end{split}
\tag{1}
\]
Indeed the coefficient of the \(r\)-local weight at valuation \(e\ge1\), after factoring out other primes, is \(2g_1+(e-1)g_2=(e+1)a_r-2ey_r/(r-1)+(e-1)y_r\), and at \(e=0\) it is \(a_r\). The same physical kernel multiplies all five terms.

With \(t=1/r\), the three exact **local density masses with the two-square representation weight** are \(1-2t,\ 4t,\ 2t^2/(1-t)\). To obtain them, sum over the two mutually exclusive roots on the norms. A valuation \(e\ge1\) has density \((1-t)t^e\) per root, with two outer allocations and \(e-1\) interior allocations. Hence
\[
(1-2t)g_0+4t g_1+\frac{2t^2}{1-t}g_2=0,\qquad
(1-2t)|g_0|+4t|g_1|+\frac{2t^2}{1-t}|g_2|=-8t g_1>0.
\tag{2}
\]
This is an exact signed identity for the proper normalizer direction, with the higher valuations included. It identifies the missing analytic input for fixed \(r\): a comparison between the short sums in (1) with the **same** \(A_r(m)\) and the **same** physical kernel, detecting the cancellation in (2). The positive joint upper bound does not furnish such a comparison.

## 3. Sharp obstruction in the existing positive upper-bound expression

An explicit positive branch of the majorant suffices. Fix \(r=13\), choose the state-zero class \(m\equiv1\bmod13\), and take the single distinguished box-2 tag \(q\) with \(m\equiv0\bmod q\). Fix the phase as usual. In marked boxes keep the degree-zero term of their absolute elementary envelopes, and in every unmarked box keep the product term \(G_j\). The constant \(g_0>0\) persists even if the negative state-zero factor is kept exactly. The tag event is the split root term of the usual \(|z_q|\) envelope. This is a joint progression with modulus \(216rq\), forms \(216r n+m_0/q\) and \(216rq n+m_0+24\), and least CRT representative \(m_0\). Here \(q\neq r\) for large \(v\). The resultant is \(216r\cdot24\), the forms are primitive, and at 2, 3 and \(r\) neither has a root. In particular the application of Nair–Tenenbaum still has the fixed discriminant parameter. This branch is native: in the phase-preserving shear of the determinant-24 seeds with bottom norm 52, \(m(t)\) is nonconstant affine modulo 13 and one Gaussian norm coordinate gives a linear root modulo the large split \(q\); the CRT class crosses the physical middle third in every sufficiently large real window. The bottom norm at 13 is isotropic but nonzero, so its dot product with the independent row is nonzero modulo 13. The shear variable range has length \(\asymp_C H/\sqrt X\) and modulus \(rq\), leaving actual matrices. Their physical kernel is one.

Let \(\mathfrak N_q\) be the **positive Corollary 3 upper-bound expression itself** on the quotient interval of the physical middle third. It is
\[
 y\prod_{p\le x}(1-\rho(p)/p)
      \prod_{i=1}^2\sum_{n\le x}\frac{F_{\mathcal P}(n)\rho_i(n)}n .
\]
Here \(y\asymp_C H/q,\ x\asymp X/q\), and the half-tilt set \(\mathcal P\) comprises split primes up to \(v\) in boxes carrying \(G_j\) (the fixed \(r\) is omitted). The omitted boxes are just the first and third plus, if desired, the one containing \(r\). This definition keeps the exact truncated root sums, not just the Euler-product upper approximation.

Those truncated sums are uniformly comparable to their Euler products over \(p\le x\). For the lower comparison, form the probability distribution on integers composed of primes \(p\le x^\eta\) with independent prime-power weights \(F_{\mathcal P}(p^\nu)\rho_i(p^\nu)/p^\nu\), normalized by their full product. Local expectation of \(\nu\) is \(O(1/p)\) uniformly since \(F_{\mathcal P}\le f_2\le\tau\) and each primitive linear root number is 0 or 1. Therefore the expectation of \(\log n\) is \(O(\eta\log x)\). For a sufficiently small fixed \(\eta>0\), Markov gives at least half of the product mass at \(n\le x\). Adding the primes from \(x^\eta\) to \(x\) changes the product by a bounded factor, by the bounded reciprocal-prime sum on that interval. This proves the lower comparison without discarding a logarithm.

The un-tilted combined Euler product is comparable to one, by the split/inert first-order cancellation and bounded fixed local factors. Forcing \(q\) changes a single factor by \(1+O(q^{-1})\). The tilt ratio then contributes
\(\exp(-2\sum_{p\in\mathcal P}1/p+O(1))\asymp(1+\log v)^{-1}\), since only boundedly many original boxes are omitted. Consequently
\[
  \mathfrak N_q\asymp_C\frac{H}{q(1+\log v)},\qquad
  \sum_{q\in\mathcal B_2}\mathfrak N_q\asymp_C \frac{H}{1+\log v}\asymp_C Ha_v .
\]
The state-zero coefficient is a fixed strictly positive constant. The box-2 tag's event upper factor has a fixed nonzero coefficient, and the positive expansion includes the degree-zero marked factors. Thus the displayed branch alone has the scale \(Ha_v\) in the existing tilted positive upper bound. This lower comparison concerns the actual Corollary 3 expression for two linear forms on their exact progression, including its truncated sums; the conclusion is a method obstruction and does not purport to lower-bound the physical short sum. Signed comparison of the five terms in (1) could bypass it.

## Exact replay

Run python3 -I -B replay.py. The script independently enumerates native determinant-24 representations in both phases for valuations 0 through 3 on either norm at \(r=13\), checks the exact arithmetic identity and the independence from other local incidences, and verifies the signed/absolute mass in (2). It also constructs the genuine \(r\)-unit and box-2 tag progressions in both fractional-start physical windows and checks the exact endpoint lattice and fixed resultant. The moving-range theorem and the truncated-sum comparison are proved above.

