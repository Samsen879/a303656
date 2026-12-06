The three-macroscopic-inert-factor chamber admits a **power-saving signed physical-minus-CRT estimate with both moduli varying**. The published Bettin–Chandee bound suffices through \(D\le X^{0.51}\). Pascadi’s November 2026 preprint extends the same argument through \(D\le X^{0.52}\). Neither proof needs a balanced factorization of the individual moduli.

### Physical discrepancy

Fix the feasible cell \(n\equiv a_*\pmod W\), with \(W\) fixed, and the actual distinct native shifts \(s,t\), with each power at most \(X^{b_1}\) for fixed \(b_1<1/2\). Let \(X/\log^C X\le Y\le X\) and \(\sqrt X\le D\). For \(D<u,v\le2D\), \((uv,W)=1\), and **exactly** \((u,v)=1\), let \(N(u,v)\) count the integers \(X<n\le X+Y\) in the cell with \(u\mid n-s\) and \(v\mid n-t\).

For arbitrary real coefficients \(|\alpha_u|,|\beta_v|\le1\),
\[
 \boxed{\displaystyle
 \sum_{\substack{D<u,v\le2D\\(uv,W)=1,\ (u,v)=1}}
 \alpha_u\beta_v
 \left(N(u,v)-\frac{Y}{Wuv}\right)
 =O(X^{1-1/500}).}
\]
The published proof has \(D\le X^{0.51}\). The preprint-based proof has \(D\le X^{0.52}\). Both bounds are uniform in the native label pair. The fixed cell can incorporate two square-root congruences when their moduli are fixed; this theorem does not assert growing-modulus uniformity.

In particular, take both weights equal to \(\mu_-\mathbf 1_{\mathcal T_D}\), with \(\mathcal T_D\) the previous three-prime family. Its signed CRT main term is a strictly positive constant times \(Y/(\log D)^3\). The displayed estimate now shows that the physical signed count has **that same leading term**, with a power-saving relative error, throughout the stated range.

### Why the moving endpoints preserve the saving

Write \(\Delta=t-s\), and fix the residue classes of \(u,v\bmod W\). Put \(j_0=(a_*-s)u^{-1}\bmod W\), viewed as an integer in \([0,W)\). Writing \(n=s+u(j_0+Wk)\) shows that \(k\equiv\Delta\,\overline{Wu}-j_0\overline W\bmod v\). Additive reciprocity gives the exact floor arguments, up to an integer independent of \(T\),
\[
 x_T(u,v)
 =\frac{T-s}{Wuv}
   -\frac{\Delta\,\overline{Wu}}v
   -\frac{j_0\overline v}{W},
 \qquad T=X,\ X+Y .
\]
Thus \(N=\lfloor x_{X+Y}\rfloor-\lfloor x_X\rfloor\), and the difference of the linear terms is \(Y/(Wuv)\). The last term of \(x_T\) is constant on the class pair. The reciprocal term at frequency \(\ell\ne0\) is a Kloosterman fraction with variables \(m=Wu,\ n=v\) and integer numerator \(-\ell\Delta\). The coprimality condition in the fraction sum is exactly the physical one, \((Wu,v)=1\).

For arbitrary bounded separated coefficients on these variables, the needed fraction bound is \(D^{2-\delta+\varepsilon}\). With a singleton numerator, Bettin–Chandee Theorem 1 gives \(\delta=1/20\) for \(|\ell\Delta|\ll D^2\), since \(W\) is fixed. Alternatively, Pascadi Theorem 1.1 gives \(\delta=1/12\) for \(0<|\ell\Delta|\ll D^{4/3}\). Both bounds permit zeroing the coefficients outside the chosen residue classes. The native determinant is nonzero, and the frequency cutoff below keeps the numerator within both ranges. [Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1](https://arxiv.org/pdf/1502.00769) · [Pascadi, *Sums of Kloosterman fractions and applications*, Theorem 1.1, preprint](https://arxiv.org/pdf/2611.34917)

The moving factor \(e(\ell(T-s)/(Wuv))\) can be retained without partitioning into small rectangles. Set \(y=\log(u/D)+\log(v/D)\) and multiply \(e(Ce^{-y})\) by a fixed smooth cutoff equal to one on \([0,\log 4]\), with \(C=\ell(T-s)/(WD^2)\). The cutoff function times this phase has \(L^2\) norm \(O(1)\) and derivative \(L^2\) norm \(O(1+|C|)\). Splitting the Fourier integral at \(1+|C|\) and applying Cauchy–Schwarz on both sides bounds its Fourier \(L^1\) norm by \(O(\sqrt{1+|C|})\). Each Fourier mode separates in \(u,v\) and preserves coefficient magnitudes. The endpoint exponential sum is therefore
\[
 O_\varepsilon\!\left(
 D^{2-\delta+\varepsilon}\sqrt{1+\frac{|\ell|X}{WD^2}}
 \right).
\]

Split each real coefficient into positive and negative parts and apply weighted Erdős–Turán to the two sets of floor arguments. Integrating interval discrepancy controls the sum of fractional parts, including points exactly at an endpoint. After summing the finitely many physical residue pairs, the error is
\[
 O_\varepsilon\!\left(
 \frac{D^2}{H}+
 D^{2-\delta+\varepsilon}
 \left(\log(2H)+\sqrt{\frac{HX}{WD^2}}\right)
 \right).
\]
Taking \(H=\lceil D^2X^{-1+1/400}\rceil\) proves the claimed bound in each range. For example, at \(D=X^{0.52}\) the leading fraction-sum exponent before \(D^\varepsilon\) is \(0.52(23/12)+1/800=0.9979166\ldots\), and \(H|\Delta|\ll X^{0.5425}\ll D^{4/3}\).

### Exact endpoint control

I checked the reciprocal floor identity on the two literal composite moduli from the previous turn, including both sides of a CRT endpoint. This replay returns counts \(1,0,1\).

Run `python3 verify.py` for exact endpoint counts.

The estimate closes the signed discrepancy on the previously identified main-order chamber at these scales. It leaves a sum over growing shared-gcd chambers and the full true Boolean pair estimate open.
