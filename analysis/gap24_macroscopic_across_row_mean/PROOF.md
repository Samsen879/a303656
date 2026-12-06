# A centered bulk mean and mean-square for fixed low-occupancy bins

Fix \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), and \(v=X^\beta\) with \(0<\beta<1/87\). Use either original phase \(73,181\bmod216\), the original bulk \(a_0\le Z-H\), and the literal real window \((Z,Z+H]\). Fix \(\beta/2<b<\beta\) and \(0<\eta<1\). Take one split anchor \(q\in[X^b,2X^b)\) and zero, one, or two primes from each of at most \(J_*\) later original bins lying below \(L^\eta\), where \(J_*\) is fixed. Keep each denominator once. Here and below all spectra are the complete original nonzero spectra in both signs. Write \(T_\alpha(Z)\) for the signed sum in this family for phase \(\alpha\). [Native low-occupancy obstruction, exact #3092 head](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd)

**Theorem.** For every real start interval \(J=[U,V]\subset[X/3,X]\) of length \(|J|\ge cX\), with \(c>0\) fixed,
\[
 \left|\frac1{|J|}\int_J T_\alpha(Z)\,dZ\right|
     \ll \frac{H}{L^2G},\qquad
 \frac1{|J|}\int_J |T_\alpha(Z)|^2\,dZ
     \ll \frac{H^2}{L^4}.
 \tag{1}
\]
The constants can depend on \(C,\beta,b,J_*,\eta,c\). These are statements about averaging the original real starts. The second estimate improves the square of the simple uniform absolute bound \(O(H(1+\log L)/L^2)\). The proof of the signed mean uses matched determinant cuts and the actual signed coefficient. The mean-square is an upper bound obtained by averaging the row weight in a thick physical count. The planted rows of #3092 remain part of the sum. For example, within each stated start interval the fraction of starts with \(|T_\alpha(Z)|>\epsilon H/L\) is \(O_\epsilon(L^{-2})\).

## Physical expression and positive thick counts

For top \(A=s^2+t^2\), \(g=1,3\), \(n=6/g\), and determinant \(sb-tc=n\), use \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\), \(m(j)=a_0+A(x+j)^2\). The full spectrum at \(D\) gives the physical factor \(J_{Z,H}(x+j)=f_{Z+H}(x+j)-f_Z(x+j)\), with the literal #2353 smoothed disks, times the row coefficient
\[
 y(D)P_D(A)\prod_{\pi\mid D}\bigl(I_\pi(m(j))-R_\pi(A)/\pi\bigr),
 \qquad I_\pi(m)={\bf1}_{\pi\mid m(m+24)}.
 \tag{2}
\]
The phase stays exact. Formula (2) uses the genuine optional polynomial: the means \(2F_Y/(108r)\) cancel per row and endpoint over the omitted divisors \(\ell\) with \(r=D/\ell\), and the resulting CRT factors expand to the centered product. The sharp replacement for \(J_{Z,H}\) is \({\bf1}_{\{Z<m\le Z+H\}}\), with error bounded by
\[
 E_Z(m)=O\!\left(\sum_{Y=Z,Z+H}(1+|m-Y|/B)^{-9/2}\right).
 \tag{3}
\]
This bound includes exact equality at either endpoint. [Exact centered physical identity](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) · [Original signed smoothing and tails](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a)

Let \(\mathcal M=\sum_D1/D\). Then \(\mathcal M\ll1/L\) by the anchor dyad and the bounded reciprocal mass of each selected native bin. Also \(\#\{D\},\max D\le X^{b+o(1)}\). In absolute bounds on (2), expand it over \(r\mid D\). The term retains the gate \(r\mid m(m+24)\) and has magnitude at most \(O(W_g(A)r/(LD))\), by the original fixed-rank extraction, where \(W_g(A)=\prod_{\pi\mid A(gA-n)(gA+n),\ \pi\equiv1(4)}(1-2/\pi)^{-1}\). The integer inside the test is nonzero on native tops. In the range \(A\ll X\), \(W_g\ll_C1+\log L\). These uses of absolute values follow the exact physical identity. [Fixed-rank signed extraction and surviving forms](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

We use the following thick count, with \(j=0,1,2\): for survivor \(r\mid D\), native tops \(A\ll X\), and any box \(|c'|,|b'|\le W\) for the shifted bottom coordinates, \(1\le W\ll\sqrt X\), the number of true determinant pairs passing the gate \(r\), with weight \(W_g(A)^j\), is
\[
 \ll \frac{W\sqrt X}{r}+\sqrt X(1+\log L)^2
                       +X^{3/4+\varepsilon}r^{3/2}.
 \tag{4}
\]
The phase may be discarded for this positive estimate. To prove it, majorize \(W_g^j\) by a constant times the same product over exceptional split primes up to \(\sqrt L\), raised to power \(j\), denoted \(V_g^j\). The discarded primes between \(\sqrt L\) and \(L\) cost a bounded Mertens ratio; those above \(L\) cost a bounded factor by \(|A(gA-n)(gA+n)|=O(X^3)\). At fixed signed top pivot \(\sigma Q\) and other coordinate \(u\), \(|u|\le Q\), equation \(\sigma Q\,t_*-uz=n'\) gives inverse classes modulo \(dQ\), \(d=(r,Q)\), with all shared digits retained. There are \(O(r)\) branches per pivot and \(O(1)\) compatible marks per actual top. The zero term for \(|z|\le W\) is \(O(W/(rQ)+1/Q)\) after counting integers of the marked digit. A dyadic pivot range of size \(Y\ge X^{1/20}\) has weighted top count \(O(Y^2)\) by the squarefree expansion of \(V_g^j\): its divisor moduli are \(X^{o(1)}\), its good residue pairs at modulus \(a\) are at most \(6^{\omega(a)}a\), and its weighted product of density factors converges. Below \(X^{1/20}\) use \(O(Y^2(1+\log L)^2)\) on the actual primitive top box. Summing the zero terms over the ranges proves the first two terms of (4). For the nonzero term the normalized Fourier sum of \(V_g^j(Q^2+u^2)\) is polylogarithmic, since each factor tests at most six residues modulo one split prime and has excess \(O(1/\pi)\). The marked inverse completion of #3039 is thus bounded by \(O_\varepsilon(X^{3/4+\varepsilon}r^{3/2})\). Fixed bounded pivots may alternatively be counted as individual lines. [Marked determinant completion](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) · [Original small-prime row envelope](https://github.com/Samsen879/a303656/commit/6d807438f67e87e01c70657f0e652c2429ac0e2e)

For \(m=O(X)\), use \(W=O(\sqrt X)\) in (4), giving \(O(X/r)\), since \(r\le X^{b+o(1)}\) and \(b<1/87\). For the strip \(0\le m-a_0\le2H\), the shifted bottom norm is \(m-a_0+n^2/A=O(H)\). Use \(W=O(\sqrt H)\) in (4). These estimates hold for the two weights \(W_g,W_g^2\) needed below.

## Mean-square on the actual interval

Put \(K_Z(m)={\bf1}_{Z<m\le Z+H}+\sum_{i=0}^1(1+|m-Z-iH|/B)^{-9/2}\). For fixed \(r\), the unweighted sum of \(K_Z(m)\) over the actual bulk, phase and surviving shifts is \(O(H/r)\) uniformly in \(Z\). This is the fixed-resultant physical estimate of #3076 in the fixed-rank version of #3080 (applicable since \(r\le X^{b+o(1)}\)), obtained from the true divided forms of resultant 24 on the literal window and dyadic tails. Cauchy–Schwarz on (2), after the physical identity, gives
\[
 |T_\alpha(Z)|^2\ll L^{-2}
 \left(\sum_{D,r}\frac rD\sum K_Z(m)\right)
 \left(\sum_{D,r}\frac rD\sum W_g(A)^2 K_Z(m)\right).
\]
The first bracket is \(O(H\mathcal M)\). For the average of the second, each \(\int_J K_Z(m)\,dZ\ll H\). For \(m=O(X)\), drop the \(Z\)-dependent bulk restriction after retaining \(A\ll X\); (4) bounds the weighted count by \(O(X/r)\). For \(m\gg X\), with top still \(A\ll X\), use the divisor bound for the ordered norm representations, \(W_g^2\ll(1+\log L)^2\), and the summable decay in (3). This far contribution to the average for each \(r\) is \(O(X^{1+\varepsilon}(B/X)^{9/2}(1+\log L)^2)\), negligible against \(H/r\). Dividing by \(|J|\ge cX\) bounds the averaged second bracket by \(O(H\mathcal M)\). This proves the mean-square in (1). [Fixed-resultant physical bound](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a)

## Freezing the optional weight for a genuinely signed mean

Take \(Y_*=L/512\) and \(\mathfrak R=\prod_{\pi\le Y_*,\ \pi\ {\rm split}}\pi\). A Chebyshev bound \(\sum_{p\le t}\log p\le4t\) for large \(t\) follows by the dyadic central binomial coefficient bound, giving \(\mathfrak R\le X^{1/64}\) for large \(X\). In the original \(P_D(A)\) replace optional variables at \(\pi>Y_*\) by the default \(4y(\pi)/\pi\), leaving the actual ones below \(Y_*\). Denote the resulting signed polynomial value by \(\widetilde P_D(A)\), a periodic function of \(A\bmod\mathfrak R\) at fixed \(g,D\).

This freezing leaves a controlled error. The variables differ only at primes of \(A(gA-n)(gA+n)\), so their absolute change sums to \(O(\sum_{\pi>Y_*,\,\pi\mid A(gA-n)(gA+n)}1/\pi)=O(1/G)\). Along the interpolation between the two variable sets, a derivative with respect to one optional prime is the original coefficient with that extra prime marked. The fixed-rank extraction bounds every such derivative by \(O(W_g(A)/L)\): the intermediate ordinary variables retain their default values and the exceptional variables stay between zero and their default. Thus
\[
 |P_D(A)-\widetilde P_D(A)|\ll W_g(A)/(L G).
 \tag{5}
\]
The frozen polynomial is also bounded by an absolute constant depending only on the rank limit, uniformly for *all* residue classes, by the marked bin bound before the Mertens factor.

Replacing the smoothed kernel by the sharp window costs \(O(B\mathcal M/L)\) in the signed mean over \(J\). Indeed each tail in (3) integrates to \(O(B)\), then (4) with \(j=1\) and the far divisor estimate apply. Replacing \(P_D\) by \(\widetilde P_D\) in the resulting sharp signed mean costs \(O(H\mathcal M/(LG))\) by (5) and the same thick weighted count. These replacements are in the mean, with the original term retained as the quantity being estimated.

## Matched cumulative cuts for the frozen coefficient

We first bound the frozen signed cumulative count of \(m\le Y\), for either \(Y=U,V\), with no bulk cutoff in this auxiliary count. Use the actual native primitive top and determinant line, retaining the phase. The determinant forces the second bottom coordinate even, and the odd phase forces the first bottom coordinate even because the original top has \(s\) odd and \(t\) even. The two top coordinates cannot tie in absolute value, so each pivot is counted once. On a top pivot \(\sigma Q\) with other coordinate \(u\), \(A=Q^2+u^2\), the pivot bottom coordinate \(z\) satisfies
\[
 z_\pm(u)=-n'u/A\ \pm\ (Q/\sqrt A)\sqrt{Y+12-g^2A-{n'}^2/A}
\]
at the two boundaries, with \(n'=\pm n\). The admissible radicand condition cuts \(|u|\le Q\) into at most a bounded number of intervals. On each piece with \(u/Q\) in an interval of length \(O(1/K_*)\), \(K_*=\lceil X^{1/16}\rceil\), both boundaries vary by \(O_C(\sqrt{X/K_*})\). This follows from the smooth coefficients on \([-1,1]\) and the square-root Hölder bound for the radicand as a function of \(u/Q\). Use a single fixed interval between the two values at a representative of that piece, **the same interval for all divisor projections**. The signed replacement error is bounded by counting two boundary strips of total width \(O_C(\sqrt{X/K_*})\).

Use modulus \(m_*=216r\) for phase and surviving marks in the matched interval. This doubles both the numerator and the denominator of the original row-mean calculation at period \(108r\), since \(m(j+108)\equiv m(j)\pmod{216}\). For a fixed primitive top, complete determinant lines modulo \(m_*\) are parameterized by an integer shift. The number of marks is the row phase count modulo 216 times the product of the surviving \(R_\pi(A)\). Resolve each branch by fixing \(u\bmod m_*\), the pivot bottom coordinate modulo \(e\), and its companion modulo \(d\), where \(d\) consists of the full prime powers in \(m_*\) supported on primes dividing \(Q\), and \(e=m_*/d\). This allows \(e\) prime to \(dQ\), and the surviving inverse class modulo \(dQ\) is
\[
 z'\equiv\bar e\,((\sigma Q t_0-n')\bar u-z_*)\pmod{dQ},\qquad
 z=z_*+ez'.
 \tag{6}
\]
Every split shared prime keeps its extra companion digit. The fixed 2 and 3 powers change the conductor and its inverse-coefficient gcd by at most a constant.

The continuous zero term per mark is the common interval length divided by \(216r Q\). Summed over genuine marks at a fixed top and multiplied by the omitted factors, it becomes that common length times the phase count and \(\prod_{\pi\mid D}R_\pi(A)/(216 D Q)\), times the common \(y(D)\widetilde P_D(A)\sum_{\ell\mid D}\mu(\ell)=0\). This cancellation is at the matched cumulative cut before estimating any completion error. Integer rounding of the branch interval costs \(O(1/(dQ))\) per mark and is covered by the following error allowance.

A completed nonzero interval count at fixed pivot and branch is \(O_\varepsilon(X^\varepsilon\sqrt{dQ})\), by completing the other-coordinate interval with real twists, applying Weil–Estermann, and summing the usual inverse-frequency coefficients. Multiplying by the frozen coefficient and omitted roots uses periodic multipliers in \(u\) of period dividing \(216\mathfrak R D\), whose absolute normalized Fourier sum is \(O_{J_*}(\mathfrak R D)\) by their bounded sup norm. A branch restriction on \(u\bmod m_*\) is handled by its indicator of normalized Fourier sum one. There are \(O_{J_*}(r)\) branches per pivot and \(K_*\) pieces. Even using the upper bound \(d\le216r\), the summed error for all \(D,r\) is
\[
 O_\varepsilon\bigl(X^{3/4+\varepsilon}K_*\mathfrak R X^{(7/2)b+o(1)}\bigr)
   =O(X^{9/10}).
\]
Here \(X^{(7/2)b+o(1)}\) covers \(\#D\) and \(D\,r^{3/2}\), and one may take \(\varepsilon=1/1024\). The same bound applies to the boundary strips, with a positive upper estimate and coefficient magnitude. Their continuous zero terms, after the absolute optional and omitted-prime weights, cost \(O(X(1+\log L)\mathcal M/(L\sqrt{K_*}))\), because there are \(O(Q)\) other coordinates at each pivot and strip width \(O(\sqrt{X/K_*})\). Thus the signed cumulative frozen count, summed over all \(D\), is \(O(X^{63/64})\) at each \(Y\). [Completed inverse coordinates and real twists](https://github.com/Samsen879/a303656/commit/6b060c3cdd301d9a0aef3e6f5158d8e5b915f388)

## Returning to the actual start average

For each physical shift the exact integrated sharp weight in the bulk is the length of
\[
 J\cap[m-H,m)\cap[a_0+H,\infty).
\]
It equals \(H{\bf1}_{U<m\le V}\) except for \(m\) within \(H\) of an end of \(J\) or \(0\le m-a_0\le2H\). The first error is bounded using the uniform gated short-interval count there and the pointwise weight \(W_g\ll1+\log L\). The second uses (4) with \(W\ll\sqrt H\). After multiplying by \(H/|J|\), both are \(o(H/(L^2 G))\): the positive main terms cost at most
\(O(H^2(1+\log L)\mathcal M/(XL)+H\sqrt{H/X}\,\mathcal M/L)\). The \(\sqrt X(1+\log L)^2\) term of (4) contributes \(O(HX^{-1/2+b+o(1)}/L)\), and its summed completion error costs \(O_\varepsilon(H X^{-1/4+(5/2)b+\varepsilon}/L)\). For the latter, \(\sum_{D,r\mid D}r^{5/2}/D\ll X^{(5/2)b+o(1)}\). Both are power savings. The matched frozen cumulative estimates at the two ends give \(O(H X^{-1/64})\) after division by \(|J|\). Combining with (5) and the original smoothing error proves the signed mean in (1).

The sharp physical window throughout is upper closed minus lower closed. Its values at the two atoms are preserved even though the individual endpoints of the real start integral have measure zero. The native #3092 planted rows have not been excluded. Estimate (1) is macroscopic-start averaging, with both frequency signs together, and leaves uniform across-row cancellation in each individual critical window and the full Boolean estimate open.

The exact replay checks three nearby planted determinant rows for each phase. It compares actual signed coefficient extraction with finite differences of the full Brun polynomial, keeps a real exceptional optional prime above the finite fixture threshold, and checks that a projection-dependent approximate cut breaks the zero-volume identity. The finite real-start overlap calculation tests the sharp physical integration step, including clipping and both atoms. Equation (1) follows from the analytic bounds above.
