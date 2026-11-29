# Chart-wide original-row closure at the native alpha=2 region

I verified **zero roots modulo \(11^{10}\) on the entire designated \(\alpha=2\) index‑76 graph of #223**. The pinned \(\alpha=2\) result in #265 covers one fixed head. The new certificate works on the whole linear head before the two branches are separated. A previously unchecked sibling has exactly \(11^{31}\) original roots modulo \(11^9\) and zero tenth lifts. [Pinned \(\alpha=2\) result](https://github.com/Samsen879/a303656/blob/15e7dc1ed6247bf48134b182e70c451ae6c41cca/analysis/r12_coefficient_support_exact_test/README.md) · [Pinned \(\alpha=3\) closure](https://github.com/Samsen879/a303656/blob/4517b5c8864d03734d396802a4a0fd76c007e08f/analysis/research/r12_native_alpha3_chart_close/README.md)

### One identity before the branch split

Set \(p=11\), with zero-based original row indices. On the \(\alpha=2\) regular graph, use \(w=(9+U,V)\). The eighth-layer equation in original row 27 is
\[
F_{27}/p^7=10(\eta_0-4\eta_1+24-8U-5V)^2\pmod p.
\]
Thus any eighth-layer root lies on the linear head. Parametrize that head by
\[
\eta=(4+4A+5V+pz,\ 7-2U+A,\ t_2,t_3,t_4,t_5,t_6).
\]
Here \(A\) ranges freely, including its higher digits. On this entire region the original evaluator gives
\[
\frac{F_{15}}{p^7}\equiv A(A-U)\pmod p,\qquad
\boxed{F_{29}-55F_{27}\equiv p^9 U^2(2U-A)\pmod{p^{10}}.}
\]
Row 15 forces \(A=0\) or \(A=U\bmod p\). If \(U\ne0\), the two-row expression is then \(2p^9U^3\) or \(p^9U^3\bmod p^{10}\), respectively. Both are nonzero.

For \(U=0\), row 15 forces \(A=pa\). On that collapsed head, the original row 27 satisfies
\[
F_{27}/p^8=7+6\ell^2\pmod p,\qquad
\ell=6+10V+4t_2+9t_3+3t_4+t_5+t_6.
\]
Vanishing would require \(\ell^2=8\) in \(\mathbf F_{11}\). The collapsed head therefore has no ninth-layer roots.

The combined linear-head check takes **190 weighted Newton nodes**, compared with 330 checks for the separate-branch method in #288. The original free-coordinate increments on the linear head have weights \(2,2,3,4,3,3,3,3,4\). The unit implicit graph has integral Taylor coefficients, so only monomials of weight at most nine contribute modulo \(p^{10}\). The corresponding Newton set is downward closed and its factorials are units. This certifies the coefficient identity throughout the region. The replay also checks that shifts of the coarse coordinates by \(p\) are absorbed by the refinement lattice, so the \(9+U\) representative covers the designated chart.

### A new positive ninth-layer sibling

Take \(U=3,V=0\) and \(\eta=(4,1,0,0,0,8,8)+pd\). The original ninth-digit matrix has rank three and the solution set is
\[
d=(0,0,\ 2+5s_0+7s_1+9s_2+4s_3,\ s_0,s_1,s_2,s_3)\pmod p.
\]
Each of the \(p^4\) choices has \(p^{27}\) original representatives modulo \(p^9\). The origin passes all 33 original equations modulo \(p^9\), and original row 29 has carry \(10\) at the next layer. Its original-coordinate SHA256 is `0e349fcbd5b18d43371fcb13e92aa34f7eec49d5b63403c9b86176c36590d96a`.


Run `python alpha2_chart.py` for all fixed weighted nodes and 242 additional authentic coarse/branch representatives. This closes the designated graph chart only, and the count is for one specified sibling.
