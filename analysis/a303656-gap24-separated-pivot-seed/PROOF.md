# A separated-pivot contribution to the original Gap-24 mixed mass

Use the unselected pool, \(H=CX^{2/3}\) with \(C>0\), \(\beta/2<b<\beta<1/87\), \(L=1+\log X\), and \(W=1+\log L\). Let \(F_{\alpha,+}\) be the original positive hit mass on residues \(0,1\bmod5\) in phase \(\alpha\in\{73,181\}\bmod216\), at a common real start \(Z\in[X/3,X]\). We construct a sub-sum of \(F_{73,+}F_{181,+}\), with \(|Q_{73}-Q_{181}|\gg\sqrt X\) and distinct true anchors, of size
\[
 \gg \frac{H^4}{X^{2+2b}L^4}.
 \tag{1}
\]
This improves the proved reflected-family lower bound by a factor \(H^2/X\asymp X^{1/3}\). The construction uses two families of positive translates, different determinant lines, and independent line parameters in the same physical norm interval. It takes neither the opposite translate nor a shared pivot from the reflected family. The lower bound in (1) is of order \(X^{-2/3-2b}\) times the critical mixed-mass scale \(H^2/L^4\). Signed adverse terms and simultaneous favorable starts remain separate.

## 1. Half-determinant origins and the exact norm center

Write a top as \(\rho=(Q,u)\), with \(Q,u\equiv659,656\bmod1080\), \(0<u<Q\), and \(A=Q^2+u^2\) in the original high-top range \([X/10^6,X/1000]\). Take a primitive integer vector \(s=(p,v)\equiv(1,1)\bmod1080\) of determinant \(Qv-up=3\). The original bottom vector is
\[
 (\zeta,\omega)=2s+j\rho.
\]
It has determinant \(Q\omega-u\zeta=6\), and the two original norm vectors \((Q-\omega,u+\zeta)\), \((Q+\omega,u-\zeta)\) give \(m,m+24\). Put \(a=p^2+v^2,\ c=Qp+uv,\ N=1+j^2\). The exact identities are
\[
 \begin{aligned}
 aA&=c^2+9, & Q&=(pc+3v)/a, & u&=(vc-3p)/a,\\
 m&=NA+4a-12+4jc
   =\frac N a (c+2ja/N)^2+\frac{9N}{a}+\frac{4a}{N}-12.
 \end{aligned}
 \tag{2}
\]
The start window and roots below use this exact norm, including the displaced quadratic center.

For phase \(73\) take \(j=46\); for phase \(181\) take \(j=216\). Substituting \(Q,u\equiv659,656\) and \((\zeta,\omega)\equiv(2,2)+j(Q,u)\bmod1080\) gives the two indicated phases and \(m\equiv0\bmod5\) in both. The tops exist on an integral line: with \(Q=659+1080x,\ u=656+1080y\), the equation becomes \(vx-py=(3-659v+656p)/1080\), with integral right side and coprime coefficients. Its solutions have step \(1080s\). A common divisor of \(Q,u\) divides 3 and \(Q\) is coprime to 3. The parameter \(c\) on this line is an arithmetic progression of step \(1080a\).

For distinct split anchors we can use the actual two norm tests. As quadratic polynomials in \(c\), the discriminants after multiplying the norm by \(a\) are
\[
 \operatorname{disc}(a m)=-4(2a-3N)^2,\qquad
 \operatorname{disc}(a(m+24))=-4(2a+3N)^2.
 \tag{3}
\]
Hence each has two simple roots if \(q\equiv1\bmod4\) and \(q\nmid1080Na(2a-3N)(2a+3N)\). These give roots in the line parameter modulo \(q\), since \(1080a\) is a unit. The two tests have disjoint root sets because \(q\nmid24\). The lower bound uses \(q\mid m\) and the original positive hit weight \(w_q(A)\gg1/L\). Both root tests are kept in the capacity bound below.

## 2. Two angular families at the same physical cut

Take \(K=\kappa H/(\sqrt X X^b)\), with a sufficiently small fixed \(\kappa>0\), and choose primitive origins in the rectangles
\[
 \begin{array}{c|cc}
 \alpha & p & v\\\hline
 73 &[K,5K/4]&[K/4,K/3]\\
 181 &[K,5K/4]&[2K/3,3K/4].
 \end{array}
\]
Both rectangles contain \(\gg K^2\) allowed origins by Möbius inversion in the fixed classes. Here \(K\asymp X^{1/6-b}\to\infty\), the primitive main Euler product is positive, and the error is \(O(K\log K)\). For each origin impose the **same** real half-open slice
\[
 Z+2H/5 < m\le Z+3H/5.
\]
Use the branch \(c>0\) of (2). On the slice \(c\asymp K\sqrt X\), \(A=(Z+o(X))/N\), and the top ratio tends uniformly to \(u/Q=v/p\). Thus each top is in the required wedge and high-top range, since \(N=2117\) or \(46657\), and \(Z\in[X/3,X]\). Each has \(a_0+H\le Z\), where \(a_0=A+36/A-12\); both norms are inside \((Z,Z+H]\).

These pivots are genuinely separated. In phase \(73\), \(A\ge X/(4\cdot2117)\) and \(Q^2\ge4A/5\) for large \(X\), so \(Q>\sqrt X/120\). In phase \(181\), \(A\le5X/(4\cdot46657)\) and \(Q^2\le A\), so \(Q<\sqrt X/190\). No closeness of pivots or top norms enters the mixed lower bound.

In the line parameter the \(m\)-slice has length \(\asymp H/(K\sqrt X)\): equation (2) gives derivative \(\asymp K\sqrt X\) per step on its positive \(c\) branch. Choose \(\kappa\) so the length is at least \(2q\) for every actual \(q\in[X^b,2X^b)\). On phase \(73\) use split anchors in \([X^b,3X^b/2)\); on phase \(181\) use those in \([3X^b/2,2X^b)\). For each origin delete only the anchor choices dividing the nonzero integer \(1080Na(2a-3N)(2a+3N)\). It excludes \(O_b(1)\) primes in the dyad. The reciprocal sum in each anchor band remains \(\asymp 1/L\) uniformly in the origin by the fixed-progression prime number theorem. Each simple residue from (3) then supplies \(\gg H/(K\sqrt X q)\) actual tops, using the literal half-open slice.

For fixed \(j\) the original labelled address determines \(s=((\zeta,\omega)-j\rho)/2\) and its line position. Thus origins, positions and anchor choices do not multiply-count the same labelled address. Different true anchors at one norm remain distinct as in the original weight sum. Per phase the resulting positive weight is at least
\[
 \gg K^2\,\frac{H}{K\sqrt X L}\sum_q\frac1q
 \gg\frac{HK}{\sqrt X L^2}
 \asymp\frac{H^2}{X^{1+b}L^2}.
\]
All products between the two phases lie in the separated-pivot, distinct-anchor part of the mixed mass at the same literal start. Multiplying the lower bounds proves (1). Equivalently this sub-sum has the same lower bound after averaging over any admissible real start interval: each row is integrated on the exact \(J\cap[m-H,m)\cap[a_0+H,\infty)\). This is only a labelled positive sub-sum. It gives no full \(H\)-scale Boolean or favorable-start conclusion.

## 3. A capacity bound allowing larger primitive origins

Allow any primitive half-determinant origins of length \(0<\|s\|\le R=o(\sqrt X)\), both signs of \(c\), all genuine split-anchor labels, and all translates \(j\) compatible with the high top and the physical norm range. There are only \(O(1)\) possible integers \(j\): \(|j|\sqrt A\le\|(\zeta,\omega)\|+2\|s\|\ll\sqrt X\) and \(A\ge X/10^6\). For each fixed \(j\), \(N=1+j^2\) is coprime to all eligible \(q\) for large \(X\). At each origin and real window, the \(m\)-condition and the high-top bounds restrict the line to at most two intervals of total length \(O(H/(\|s\|\sqrt X))\) in the step parameter. Indeed \(|c|\asymp\|s\|\sqrt X\) by \(aA=c^2+9\). In the admissible range the derivative in the step parameter has magnitude
\[
|2160(Nc+2ja)|\gg\|s\|\sqrt X
\]
on each of the two branches, since \(a=o(X)\). The high-top band on each \(c\)-branch is an interval on which the norm is monotone, so this lower bound applies between any two admissible positions.

Every anchor permits at most four line residue classes, also when \(q\mid a\). If \(q\nmid a\), the two norm tests are nonzero quadratics of degree two. If \(q\mid a\), then \(c^2=-9\bmod q\) makes \(c\) a unit and its translate by \(1080a\) is constant modulo \(q\). Meanwhile \(A\) is affine in the line position with nonzero coefficient \(2160c\), so each norm test gives exactly one root. Thus at most \(O(H/(\|s\|\sqrt X q)+1)\) hits contribute from an origin and anchor, with the exact norm and mate gates intact.

Using \(w_q(A)\ll W/L\), \(\sum_{0<\|s\|\le R}\|s\|^{-1}\ll R\), and the actual dyad bounds \(\sum_q q^{-1}\ll 1/L\), \(\#\{q\}\ll X^b/L\), the total weight of **all** such addresses in one phase is at most
\[
 \ll \frac W{L^2}
     \left(\frac{HR}{\sqrt X}+X^bR^2\right).
 \tag{4}
\]
This bound counts a row more than once if the expanded origin family permits it, which is valid for the upper bound. At \(R\asymp K\) it matches the lower bound up to the \(W\) factor. Even taking \(R\asymp H/\sqrt X\) gives at most \(O(W^2 H^4 X^{-2+2b}/L^4)\) in the cross-phase product, a power below \(H^2/L^4\). More generally (4) is \(o(H/L^2)\) when \(R=o(\sqrt{H/(X^b W)})\), since on that range \(WR/\sqrt X=o(1)\). This is a capacity obstruction for the entire indicated small-origin parametrization, with all anchor roots included.

The unselected signed margins \(D_\alpha=F_{\alpha,0}+F_{\alpha,1}-3F_{\alpha,3}\) require the adverse residue on the same real starts. A lower bound on their clipped product at scale one would require mixed positive mass at scale \(H^2/L^4\); that mixed mass alone would still leave the clipping and sign problem. Neither (1) nor (4) settles these two remaining requirements.

## Offline replay

Run python3 -I -B verify.py. The replay uses the standard library and the SHA-256-pinned sibling native fixture for the original rational Brun weights. It checks actual separated top directions and pivots on one shared rational cut, both positive phase marks and root equations, the singular \(q\mid a\) linear case, the adverse phase-\(181\) row in residue \(3\bmod5\), and both exact endpoint atoms.

- [Original weights, phases and real start inputs](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 c3004f8dbccd1a1d42cb25f0f8fb1e2f414e370863a29d5634a6fea5f8bf90ca.
- [Reflected same-top contribution used for the order comparison](https://github.com/Samsen879/a303656/pull/3373).
