# Certified embedding trace veto for an interval of rank-7 circle charts

**Every integer radius \(2^{38}\le |s|\le2^{39}\) is obstructed for the circle chart.** This interval is far below the previous \(2^{446}\) integer-height cutoff. The proof uses the degree-27 field square condition directly. It checks 8192 fixed conjugate patterns and applies to the entire interval without testing individual radii. The frozen integer \(C\) remains **UNKNOWN**.

### Trace obstruction

Use the same literal data
\[
G(Y)=Y^{27}-Y^{20}+A,\quad A=3^{540}-3^{113}+7986363,\quad
T=5^5,\quad r=3^{20}.
\]
In the previously certified degree-27 field \(E=\mathbb Q(\beta)\), \(G(\beta)=0\), a global circle chart requires
\[
(\alpha-T)^2-s^2=(x+y\alpha)^2,\qquad \alpha^2=\beta,\quad x,y\in E.
\]
In particular \(xy=-T\), and \(w=x^2\) satisfies
\[
w^2+(u-\beta)w+\beta T^2=0,\qquad u=s^2-T^2.
\]
For integer \(s\), both \(w\) and \(x\) are algebraic integers by monicity.

Index the roots of \(G\) by \(\gamma_j=-r\zeta_{27}^j\), where \(\zeta_{27}=e^{2\pi i/27}\). The exact perturbation bound is
\[
\beta_j=\gamma_j+\frac{\gamma_j^{-6}}{27}+e_j,
\qquad |e_j|<r^{-13}.
\]
To certify it, put \(Y=\gamma_j(1+z)\) and \(\epsilon=\gamma_j^{-7}\). The scaled polynomial has linear part \(27z-\epsilon\). On \(|z-\epsilon/27|=r^{-14}\), the binomial remainder and the constant perturbation together are smaller than \(27r^{-14}\). The disjoint Rouché discs account for all 27 roots.

For \(2^{38}\le |s|\le2^{39}\), we have \(2^{75}<u<2^{78}\). At each root \(\beta_j\), the two possible values of \(w\) are a small root \(h(\beta_j)\) and a large root \(-u+\beta_j-h(\beta_j)\), with \(|h(\beta_j)|<4T^2r/u<1\). The large root is negative at the real embedding, so \(w=x^2\) takes the small root there. Let \(J\) be the set where it takes the large root. This is a union of conjugate pairs among the other 26 embeddings, giving \(2^{13}=8192\) possibilities.

Every small branch gives \(|x|<2r/\sqrt u\). At a large branch, \(\Re w<-u/2\) and \(|\Im w|<2r\), so \(|\Re x|<2r/\sqrt u\) as well. Thus \(|\operatorname{Tr}(x)|<54r/\sqrt u<1\). The trace is an integer and therefore zero. It follows that \(\operatorname{Tr}(w)=\operatorname{Tr}(x^2)\) is even, by the second elementary symmetric coefficient of \(x\).

The quantity \(\operatorname{Tr}(w)+|J|u\) differs from \(\sum_{j\in J}\gamma_j\) by less than \(2^{-10}\). The exact mask calculation gives the following exhaustive cases.

- **Nonrational cyclotomic trace.** Its distance from every integer is greater than \(2^{-10}\).
- **Cyclotomic trace \(r\).** This is odd, whereas \(\operatorname{Tr}(w)+|J|u\) is even.
- **Empty \(J\).** Every conjugate of the nonzero algebraic integer \(w\) has modulus less than one, impossible for its norm.
- **Nonempty \(J\) with cyclotomic trace zero.** The small-root expansion gives a strictly nonzero trace correction of absolute value less than one.

For the last case, write \(h(Z)=-\sum_{\ell\ge1}c_\ell Z^\ell\). The quadratic formula gives
\[
\frac{T^2}{u^\ell}\le c_\ell\le \frac{2^\ell T^2}{u^\ell}.
\]
For example, expanding in Catalan numbers gives \(c_\ell u^\ell/T^2\) as the sum of \(\mathrm{Cat}_{n-1}(T^2/u)^{n-1}\binom{\ell+n-2}{2n-2}\) for \(1\le n\le\ell\). The mask calculation finds the first nonzero moment \(m=3\) or \(9\), with \(\left|\sum_J\gamma_j^m\right|>r^m\). Since the full root moments vanish for \(1\le\ell<27\), the leading trace correction is \(2c_m\sum_J\gamma_j^m\). Its tail is less than one eighth of its magnitude.

The \(m=9\) case needs the first-order root correction. Its sole mask is \(J=\{j:3\nmid j\}\). This set and its complement are invariant under \(j\mapsto j+3\bmod27\), so the terms in \(\gamma_j^{-6}\) cancel in the raw trace, and the terms in \(\gamma_j^{\ell-7}\) cancel in the signed small-root trace for \(1\le\ell\le6\). Expanding \(\beta_j^\ell\) gives a remainder bounded by \(128r^{\ell-14}\) for those six powers. For higher powers the bound \(|\beta_j^\ell-\gamma_j^\ell|\le\ell(2r)^{\ell-1}r^{-6}\) suffices. The replay checks that the resulting perturbation is less than one eighth of the leading term throughout the interval. Thus the correction cannot vanish. The same comparison for \(m=3\) uses the uniform \(r^{-6}\) root error directly.

### Exact replay


Run `python -I -B verify.py`. Root independently replayed every exact mask and coefficient/error assertion. No literal C decision and no claims outside stated interval.
