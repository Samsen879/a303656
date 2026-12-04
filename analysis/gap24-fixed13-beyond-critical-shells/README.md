# Gap-24 fixed-13 beyond-critical primitive-row dyads

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The original coefficient formula, local kernels, level 216 and radial multiplier are from [#3539 at 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md). This increment uses the differenced inverse bound from the critical shell. Its rational exponential-sum input is the [prime-field Weil bound for rational additive phases](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf). The [Erdős–Turán inequality](https://users.renyi.hu/~p_erdos/1948-02.pdf) controls each literal floor error.

## Result

Fix \(C>0,\ 0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(Y=\sqrt X\), \(W=H/Y\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(\delta=\epsilon H/X\). Retain the original residual \(b=13\) with a positive prime in box 2, no positive prime in \((v/4,v]\), and all other original allowed positive choices. Let \(B\asymp X^\beta\) be the primitive bottom-row dyad. For every fixed \(3/8\le\beta<25/66\) and \(\xi>0\), its nonisotropic geometric contribution satisfies
\[
|\mathcal G_{13,\alpha,\mathrm{shell}}(X,Z)|
 \ll_{C,\epsilon,\beta,\xi} Ha_v\,X^{-(25-66\beta)/42+\xi}.
\]
The quantifiers are all sufficiently large real \(X\), every real \(Z\in[X/3,X]\), both original phases \(\alpha=73,181\bmod216\), and all gcd fibres \(d\mid24\). For example \(\beta=17/45>3/8\) gives a \(1/630\) power margin before \(X^\xi\). The literal kernel endpoints \(Z,Z+H\) are retained, as are the original signs and exact CRT positive means. This is a geometric bound.

The same differentiation plus a hard split into good and exceptional moduli, without averaging the residual squarefull factor, has the smaller positive-budget frontier \(31/82\). Averaging a fourth-root moment of that factor gives \(25/66\). The latter is the sharp frontier of the displayed positive upper-bound terms; there is no assertion of a lower obstruction for the physical shell.

## 1. Exact endpoint functions and original smoothing

As in the critical shell, write a primitive row, after an orthogonal signed column rotation for the unweighted count only, as \((c,q)\), \(q\asymp B,\ |c|\le q,\ (c,q)=1\). With actual bottom row \(d(c,q)\) and \(k=24/d\), the top row \((A,b)\) satisfies \(A=(bc+k)/q\), so \(bc\equiv-k\bmod q\). At physical level \(m\) the two exact branches for \(b\) are
\[
 F_\pm(c;m)=-\frac{kc}{q^2+c^2}
 \pm\frac{q}{\sqrt{q^2+c^2}}
   \sqrt{4m+48-d^2(q^2+c^2)-k^2/(q^2+c^2)}.
\]
These formulas come from the exact Frobenius norm and determinant. Since \(B=o(\sqrt X)\), over physical levels \(m\asymp X\) and \(|c|\le q\) the root is \(\asymp Y\). Differentiation in \(c/q\) gives the uniform bounds
\[
 \partial_c^jF_\pm=O(Y/B^j)\ (j=2,3),\qquad
 \|\partial_mF_\pm\|_\infty+\operatorname{TV}_c(\partial_mF_\pm)
       \ll X^{-1/2}.
\]
Indeed \(d^2(q^2+c^2)\) and each of its first three derivatives in \(c/q\) are \(O(B^2)\), and the reciprocal part and its derivatives are \(O(B^{-2})\). Thus the differentiated square root and its normalized derivatives are at most \(O(Y)\). The two literals on either branch are separated by \(O(W)\).

The original four-disk convolution is unchanged. On a fixed radial ray from \(i\), the two disks about each smoothing point \(u\), \(d(u,i)\le\delta\), intersect the ray in initial intervals, since \(i\) is inside both. Their literal final radii lie within \(\delta\) of \(R(Z)\) and \(R(Z+H)\). Their physical interval has length \(O_{C,\epsilon}(H)\) in \(m\asymp X\). Each such two-endpoint comparison has exactly the bounds above. For a positive supported-mass estimate one may also use their containing support interval without changing the physical weight in the original signed sum.

## 2. The modulus moment

Write \(q=q_1q_2\), where \(q_1\) contains the primes with exponent one and \(q_2\) contains the other prime powers. For a consecutive interval \(I\) of at most \(q\) integers, let
\[
 S_h(F)=\sum_{c\in I,\ (c,q)=1} e_q(-hk\bar c-hF(c)).
\]
Use the short-lag bound with \(1\le S\ll B\) (here \(S\) is a lag length). For completeness, differencing by \(s\) gives the exact inverse phase \(hks\overline{c(c+s)}\) on the simultaneous unit restriction. Its completion at the squarefree part is bounded prime by prime by the rational Weil bound, apart from primes dividing \(hks\) where the trivial bound suffices. The completed sum at \(q_2\) is bounded trivially. This gives
\[
 \ll_\xi B^{1/2+\xi}q_2^{1/2}(h,q_1)^{1/2}(s,q_1)^{1/2}
\]
uniformly in the integer linear frequency. Completing an interval with a real linear twist has normalized Fourier \(\ell^1=O(1+\log q)\) by geometric sums. The differenced phase curvature is \(O(hYs/B^4)\) because it uses the difference of \(\partial_c^2F\) at distance \(s\). Thus its bounded-variation tangent reduction costs \(1+(hYs/B^2)^{1/2}\). At the choices below the tangent blocks have length at least one. Van der Corput with \(S\) shifts and \(\sum_{s\le S}(s,q_1)^{1/2}\ll_\xi S B^\xi\) now gives
\[
 |S_h(F)|\ll_\xi \frac B{\sqrt S}
  +B^{3/4+\xi}q_2^{1/4}(h,q_1)^{1/4}
            \bigl(1+(hYS/B^2)^{1/4}\bigr).
 \tag{1}
\]
This is uniform over all moduli and partial intervals. In particular it still applies when \(q_1=1\). The powerful part appears only to the power \(1/4\) after the square root.

A reusable moment estimate is
\[
 \sum_{q\ll B}q_2^\gamma\ll_\gamma B\qquad(0\le\gamma<1/2).
 \tag{2}
\]
Indeed a given powerful integer \(u\) can be the powerful part of at most \(O(B/u)\) moduli. The series over such \(u\) of \(u^{-(1-\gamma)}\) converges, by its local factors \(1+\sum_{e\ge2}p^{-e(1-\gamma)}\). Dyadically, the contribution to the fourth-root moment from \(q_2\asymp U\) is \(O(BU^{-1/4})\), since there are \(O(Z^{1/2})\) powerful integers up to \(Z\). Thus the exceptional moduli with large repeated-prime factors are included in (2), even though their local completed sums were bounded trivially in (1). This avoids a threshold loss.

## 3. Endpoint pairing and optimized power budget

For each \(c\), the exact hard strip count in \(b\equiv-k\bar c\bmod q\) is a difference of two floors with arguments \((F_i(c)+k\bar c)/q\) on a branch. A literal endpoint atom is included by its exact equality count. Erdős–Turán for arcs, including arbitrarily short enclosing arcs for atoms, bounds the absolute floor discrepancy by
\[
 O\left(B/K+
 \sum_{1\le h\le K}h^{-1} (|S_h(F_1)|+|S_h(F_2)|)\right).
\]
The zero-mode strip length costs \(O(W)\) per modulus. Since
\(\sum_{h\le K}(h,q_1)^{1/4}/h\ll_\xi X^\xi\), (1) and (2) give, for the total support count (summing branches and the boundedly many gcd fibres),
\[
 N(B)\ll_\xi X^\xi\left(
 WB+\frac{B^2}{K}+\frac{B^2}{\sqrt S}
 +B^{7/4}\bigl(1+(KYS/B^2)^{1/4}\bigr)\right).
 \tag{3}
\]
This pays the endpoint remainders; they are not given a fictitious sign. The true paired principal Fourier difference has the additional gain \(O(hW/B)\): differentiate \(S_h(F_\pm(\cdot;m))\) in \(m\) and apply partial summation using the total variation bound for \(\partial_mF_\pm\) and (1) on partial intervals. The integral is between the literal levels or between those from the same smoothing point. For the chosen \(K\), the largest such factor is \(KW/B\ll X^{(2-12\beta)/21}\), a saving throughout this range.

For \(X^{3/8}\lesssim B\lesssim X^{2/5}\), the balanced choice is
\[
 \mathcal E=B^{11/7}X^{1/14},\qquad
 K\asymp B^2/\mathcal E=B^{3/7}X^{-1/14},\qquad
 S\asymp K^2.
\]
Both cutoffs are at least one and \(S\ll B\). The curvature factor \(KYS/B^2=B^{-5/7}Y^{4/7}\) is at least constant in this range, so the \(B^{7/4}\) term is absorbed. The three positive costs \(E_1=B^2/K\), \(E_2=B^2/\sqrt S\), and \(E_3=B^{5/4}Y^{1/4}(KS)^{1/4}\) obey the exact budget identity
\[
 E_1 E_2^2 E_3^4=B^{11}Y.
\]
The balanced choice makes each \(\asymp\mathcal E\). At \(B\asymp X^{25/66}\) this product is \(\asymp H^7\), so those costs cannot all be \(o(H)\) for any retuning. This is an obstruction to improving the stated upper-bound terms by cutoffs alone. It says nothing about a lower bound on the actual discrepancy or the physical signed sum.

For comparison, if one hard-splits at \(q_2\le X^\delta\), the good error in (3) carries an extra \(X^{\delta/4}\), and there are \(O(BX^{-\delta/2})\) exceptional moduli by the same powerful-integer count. Paying those by the old tangent bound gives error exponent \(1/6+4\beta/3-\delta/2\). For saving \(s\ge0\), the minimal choices in that split are \(K=X^{2\beta-2/3+s}\), \(S=X^{4\beta-4/3+2s}\), and \(\delta=8\beta/3-1+2s\). The curvature term for good moduli has exponent \(41\beta/12-5/8+5s/4\), so the resulting frontier is \(31/82\) with saving \((31-82\beta)/54\). The moment estimate replaces this split and raises the frontier to \(25/66\).

## 4. Original geometric words and all starts

For each original positive support \(a\) retain the exact signed Brun coefficient \(B_{13a}\), full \(k_{13}^-\), and exact CRT positive means \(\beta_p=p^{-1}\sum_{t\bmod p}k_p^+\), including the genuine \(S=2\) state. The exact separated row mean on the dyad costs at most
\[
 \frac{HB}{\sqrt X}\sum_a |B_{13a}|\,8^{\omega(a)}/a
 \ll \frac{HB}{\sqrt X}(1+\log v)^4 .
\]
The preceding signed row averages may be retained too, since \(B^2=o(X)\) and the identical real-volume derivative estimates hold. For the residual one may pay the exact supported geometric absolute mass plus this mean bound. At a native matrix,
\[
 \sum_a |B_{13a}|\!\prod_{p\mid a}|k_p^+|
 \ll \prod_{p\le v,\ {\rm split}}(1+2/p+y_p|k_p^+|)
 \ll_\xi X^\xi .
\]
The first inequality is the literal coefficient expansion using \(y_pG_p=2/p\) and \(|\rho_v|\le1\); the second uses \(y_p|k_p^+|\le2/p+1_{p\mid m(m+24)}\). The full fixed negative kernel is bounded. The drop of phase and finite positive conditions occurs only for the support count (3). In the geometric quantity the phases, gcd fibres, and entire literal \(Z,Z+H\) kernel are unchanged. Since \(a_v\gg(1+\log v)^{-1}\), (3) with the optimized parameters proves the displayed rate \(s=(25-66\beta)/42\). The endpoint estimates are uniform in every real start and also apply within the original four-disk average. The row cut is a geometric restriction.

## Exact replay

Run python3 -I -B replay.py. The finite replay checks the powerful-part grouping and constructs squarefree and squarefull primitive moduli at scale \(X^{17/45}\), with genuine original phase matrices, gcd fibres \(1,3,4\), both branches, and both literal endpoint atoms. It checks the exact rational completed-square equation and the two parameter frontiers. The proof treats all gcd fibres; the finite replay is a control of the identities.


Pinned critical-shell differencing proof: [#3629](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-shell/README.md).
