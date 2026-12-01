# Identify the native p-class diagonal barrier at mixed exponent .27

The \(p\)-residue Cauchy–Schwarz method reaches a genuine diagonal barrier at exponent \(.27\). On an actual weighted part of the native area sector, the diagonal cost alone is at least
\[
\frac{Y\,X^{\,2\beta-.54}}{(\log X)^3}
\qquad\bigl(.27<\beta<.28,\ f\asymp X^\beta\bigr).
\]
Thus estimating that diagonal and the off-diagonal separately in absolute value cannot give an \(o(Y/\log X)\) bound above \(.27\). This is a lower bound for the **cost of that proof method**. The signed mixed sum can still be smaller.

### A second moment on the actual displacement interval

For an odd prime modulus \(\ell\), use the normalized local factor from the completed native phase:
\[
L_\ell(n)=\ell^{-1/2}\mathbf1_{n\ne0}
\sum_{x\bmod\ell}^{*}
 e_\ell\!\left(cn(x-J/x-b_*)+\gamma x\right),
\qquad cJ\ne0\bmod\ell.
\]
At packet primes the same estimates hold for the centered factor, zero-extended on the forbidden residue. Uniformly in the phase parameters,
\[
\sum_n|L_\ell(n)|^2=\ell+O(\sqrt\ell),\qquad
\sum_n|L_\ell(n)|^2 e_\ell(-hn)=O(\sqrt\ell)\quad(h\ne0).
\]

To prove this, first include \(n=0\) and use orthogonality. The curve equation is \(x-J/x-y+J/y=h/c\) and the remaining phase is \(\gamma(x-y)\). At \(h=0\), the two components \(x=y\) and \(xy=-J\) give the formula by ordinary Kloosterman bounds, with their intersection counted once. At \(h\ne0\), the curve is geometrically irreducible: its discriminant as a quadratic in \(x\) is \((y-J/y+h/c)^2+4J\), which has a simple zero over the algebraic closure. Indeed, a nonzero translation cannot preserve the two distinct critical values of \(y-J/y\) in odd characteristic. If \(\gamma\ne0\), the branch \(y\to\infty,\ x=O(1/y)\) gives a simple pole of the phase. If \(\gamma=0\), the point count is \(\ell+O(\sqrt\ell)\). In that case the deleted \(n=0\) term is \((\ell-1)^2/\ell\), canceling the main term at \(h\ne0\). Subtracting the packet mean costs \(O(\sqrt\ell)\) in each complete moment. [Bombieri’s additive curve bound](https://www.mathnet.ru/eng/mat462).

For prime \(f\) and any interval \(I\) in a prescribed low class modulo \(M\), CRT and interval completion now give
\[
\sum_{\Delta\in I,\ \Delta\equiv r\ (M)}
 |L_f(\Delta)L_q^\circ(\Delta)|^2
 =
 \bigl(1+O(f^{-1/2}+q^{-1/2})\bigr)
 \#\{\Delta\in I:\Delta\equiv r\bmod M\}
 +O(\sqrt{fq}\log(2fq)).
\]
The Fourier terms nonprincipal at both primes cost \(O(\sqrt{fq}\log(2fq))\). The terms principal at exactly one prime cost only \(O(\sqrt f\log(2f)+\sqrt q\log(2q))\), by summing the interval transform on the corresponding frequency subgroups.

### Why the physical endpoint weight does not remove the diagonal

Take the \(e=d=1\) term of the exact coprimality expansion, with the original low progressions and nonnegative smooth cutoffs positive on an interior direction box. Keep the original endpoint weight. Select the top dyadic subintervals of the original split-prime bands, so \(p\asymp X^{.28}\), \(q\asymp X^{.29}\), and select prime \(f\asymp X^\beta\). The conditions \(f,p,q\nmid MJ\) remove only \(O(1)\) primes from each of these intervals. Write \(D=pq\) and \(T_0=fD/R\), where \(R=\sqrt{X/49}\).

Use lattice points \(|U|,|V|\le cT_0\) and displacements \(|\Delta|\le cT_0\), for a sufficiently small fixed \(c>0\). The actual transform uses \(B=\Delta-U,\ G=V,\ \xi=-\Delta/(fMD)\). On the support of the physical weight, \(v=O(R)\), and the direction indices have sizes \(O(R/f)\) and \(O(R)\). Hence the Fourier arguments from \(v,G,B\) are \(O(c)\). The direction transform, including \(1/A\), has modulus \(\gg Y/f\) on this box: rotate by the constant low phase and bound its real part below by a fixed fraction of the positive weight. This uses the original endpoint support, where \(H\asymp Y/R\).

Since \(T_0/\sqrt{fq}\) grows by a power of \(X\), the completed second moment above shows that the diagonal in the \(p\)-class Cauchy–Schwarz step is \(\gg T_0\) before the direction weight. Its other Cauchy factor is \(\asymp p\), by the full-period second moment of \(L_p^\circ\). The resulting diagonal cost per lattice point is thus at least the unweighted \(\sqrt{pT_0}\) scale times the actual transform and completion factors.

There are \(\gg T_0^2/D\) lattice points in the selected box. The simultaneous lattice \(U\equiv\omega V\bmod D\) is a Gaussian ideal of index \(D\), hence a rotated square lattice of spacing \(\sqrt D\). Including the simultaneous multiplier and the normalization \(1/(fD^3)\), the diagonal cost per \((f,p,q)\) is at least
\[
\frac{T_0^2}{D}\,
\frac{Y/f}{\sqrt f\,D^{3/2}}\sqrt{pT_0}
\asymp \frac{Y}{X}\frac{f\sqrt p}{\sqrt R}.
\]
Summing these dyadic intervals gives the stated lower bound. The split-prime counts here use the prime number theorem in the fixed class \(1\bmod4\). [De la Vallée Poussin’s prime number theorem in progressions](https://books.google.com/books/about/Recherches_analytiques_sur_la_th%C3%A9orie_d.html?id=7e0GAAAAYAAJ).

Conditioning on both \(p,q\) at the outset, or both \(p,f\), gives at most one displacement per class in this box, because \(T_0/(pq)\ll f/R\) and \(T_0/(pf)\ll q/R\). That leaves no within-class signed averaging. To advance this route, the \(p\)-conditioned off-diagonal must be kept signed against the diagonal, or cancellation must be obtained across lattice points or packet addresses before the separate Cauchy–Schwarz bounds.


### Replay

Run `python3 -I -B replay.py`. Exact finite moment controls replayed. Candidate weighted-box lower bound for the cost of treating the Cauchy–Schwarz diagonal and off-diagonal separately, not a lower bound for the signed original sum. Includes the cyclic conductor-cutoff obstruction to a nonnegative pointwise hit minorant. No Boolean pair improvement.
