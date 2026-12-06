**The separate-coefficient route cannot give infinitely many lifts with a fixed pair.** For two distinct admissible coefficients \((D_A,D_B)\), the simultaneous \(+9\) cover has degree \(4\) and genus \(13\) over the original Pell conic. Over the doubled-coordinate conic the degree is \(4\) and the genus is \(5\). This proves finiteness even for rational lifts, with arbitrary coordinate denominators. A square-product subfamily also admits an elementary, effective exclusion.

### Degree, genus, and coincidences

On the frozen progression put
\[
y+w\sqrt{250}=(39480499+2496966\sqrt{250})^{R+Mk},
\qquad Z=2yw,\qquad U=Z/3.
\]
Here \(U\) is integral, and \(t+9=9AB\) with \(A=1+30U^2\) and \(B=1+150U^2\). The diagonal covers from #624 require
\[
\eta_A^2=1+D_AU^2,\qquad \eta_B^2=1+D_BU^2 .
\]
For the factor with coefficient \(c\in\{30,150\}\), the admissible types are \(D=c-a^2\) and \(D=c(1+r^2)\), with \(a,r\in\mathbb Q\). The resulting norms are \(\eta^2+(aU)^2\) and \(N((\eta+ir)/(1+ir))\), respectively. [#624, exact diagonal-cover criterion](https://github.com/Samsen879/a303656/pull/624/files)

Over \(\overline{\mathbb Q}\), use \(v=y+w\sqrt{250}\) as a parameter on the original conic. Then
\[
U=\frac{v^2-v^{-2}}{6\sqrt{250}},\qquad
1+DU^2=\frac{D v^8+(9000-2D)v^4+D}{9000v^4}.
\]
The numerator, as a quadratic in \(v^4\), has discriminant \(36000(2250-D)\). For \(D\ne0,2250\), it gives eight simple zeros and the poles have even order. The zero sets of two different coefficients are disjoint, since a common zero would force \(D_A=D_B\). Thus the two square classes are independent, even over \(\overline{\mathbb Q}\). The degree-four cover has sixteen branch points, with two points of index two over each. Riemann–Hurwitz gives \(2g-2=-8+32=24\).

The doubled conic is \(Y^2=1+2250U^2\), with \(Y=1+500w^2\). Its torus parameter is \(v^2\), so the same calculation gives four simple zeros per coefficient. Its joint cover has \(2g-2=-8+16=8\).

| Number of distinct coefficients outside \(\{0,2250\}\) | Components | Degree per component over its base conic | Genus on original conic | Genus on doubled conic |
|---:|---:|---:|---:|---:|
| 2 | 1 | 4 | 13 | 5 |
| 1 | 2 | 2 | 3 | 1 |
| 0 | 4 | 1 | 0 | 0 |

At \(D=0\) the square root is \(\pm1\), and at \(D=2250\) it is \(\pm Y\). Equal coefficients give the two components \(\eta_A=\pm\eta_B\). Neither exceptional coefficient is admissible for either factor. At \(D=0\), the low type would require \(30\) or \(150\) to be a square. At \(D=2250\), the low type is negative and the high type requires \(r^2=74\) or \(14\). The equal-coefficient case already has no frozen lift by the exact 79 obstruction in #624. [#624, frozen shared-coefficient obstruction](https://github.com/Samsen879/a303656/pull/624/files)

Faltings’ theorem now gives finitely many rational lifts for each distinct admissible pair. The frozen indices are distinct points on the original conic. Consequently, a finite menu of coefficient pairs covers only finitely many indices. Any infinite family obtained through these diagonal covers would have to use coefficient pairs of unbounded rational height. The proof gives no uniform bound or census of the isolated lifts. [Faltings’ finiteness theorem](https://geodesic.mathdoc.fr/item/IM_1983__73_143051/)

### Effective square-product exclusion

Suppose \(D_A,D_B>0\) are distinct and \(s=\sqrt{D_AD_B}\in\mathbb Q\). Choose an integer \(L\) clearing the denominators of \(D_A,D_B,s,(D_A+D_B)/(2s)\). For integer \(U\), rational lifts imply \(L\eta_A,L\eta_B\in\mathbb Z\). The integers
\[
X=L^2\left(sU^2+\frac{D_A+D_B}{2s}\right),\qquad
N=L^2|\eta_A\eta_B|
\]
satisfy
\[
X^2-N^2=L^4\frac{(D_A-D_B)^2}{4D_AD_B}>0.
\]
The right side is fixed and is at least \(2X-1\). This bounds \(U\) explicitly and leaves only a divisor-pair test.

For example, \(D_A=30\) and \(D_B=750=150(1+2^2)\) are two distinct admissible coefficients. Their lifts would satisfy
\[
(750U^2+13)^2-(5\eta_A\eta_B)^2=144.
\]
Here both \(\eta\)'s would be integral. For \(|U|\ge1\), the gap to the next lower square is at least \(2\cdot763-1>144\). **This specific unequal pair admits no nonzero integer \(U\)**, on or off the frozen orbit.

For a positive control with unequal coefficients, \(U=1820\) gives \((D_A,\eta_A)=(29,9801)\) and \((D_B,\eta_B)=(76047/98,50699)\). Both norms have integer coordinates, respectively \((9801,1820)\) and \((9801,20020)\). This point is outside even the doubled Pell conic. For a literal negative control, the frozen index \(K=18160658398237794025414\) gives \(v_{1525331}(B)=1\), so it has no admissible \(B\)-lift at any coefficient. The attached replay verifies both arithmetic controls and \(v_{4259}(2t+73)=1\). No new prime panel or tenth norm is claimed.

Run `python replay.py` to reproduce the arithmetic controls.
