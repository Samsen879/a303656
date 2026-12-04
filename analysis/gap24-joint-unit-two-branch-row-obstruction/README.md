# Gap-24: both native branches saturate rowwise Cauchy–Schwarz

The joint-unit groups can align on **both radial branches of the same native row**, with the actual signed Brun coefficients. For each original phase I obtain row pairs for which
\[
\frac{\left|\sum_{A\ne0}U_A(Z)\right|}
     {\left(\sum_{A\ne0}|U_A(Z)|^2\right)^{1/2}}
=(1+o(1))\sqrt{g-1}.
\]
Here \(U_A\) sums the two branches in group \(A\) after imposing \((h,pg)=1\) and completing all native frequencies. This rules out a uniform power improvement over the \(\sqrt g\) Cauchy–Schwarz factor in an aggregation argument applied separately to each row.

### Native pairs with the same signed weight

Put \(M=216\cdot13^2\). Choose \(q=pgr\equiv1\bmod M\) at the previous prime scales and take
\[
c=(tq-24)/b_0,\qquad
(a_\pm,b_\pm)=(t,b_0)\pm Mj(c,q).
\]
For phases \(73\) and \(181\), respectively, use \((b_0,t)=(255727,146239)\) and \((401581,219085)\). Impose \(q\equiv24\bar t\bmod b_0\) and \(q\equiv1,2\bmod5\), respectively. These are compatible unit conditions on \(q\). They put \(c/q\) strictly inside \([1/2,3/5]\), give determinant \(24\), and give the original phase and \(v_{13}(m_\pm)=1\). The original CRT sheet modulus \(W\) is a unit at \(q\), since its primes are at most \(X^{1/128}\) apart from the fixed base factors.

Choose \(j\equiv0\bmod5\) in an interval of length \(\asymp X^{1/10}\) with both levels in the interior of the original start range. Then
\[
m_+-m_-=Mj(tc+b_0q)=O(\sqrt X)=o(H).
\]
A common window therefore puts both atoms on the plateau of the original four-disk smoothing.

There are admissible \(j\) for which **both branches have \(S_\ell=0\)** at every split positive prime \(\ell\le v/4\), excluding the fixed negative prime \(13\). The chosen residues handle \(5\). Each remaining split prime excludes at most eight residues from the four norm polynomials. Each polynomial is nonzero modulo \(\ell\): if its quadratic coefficient vanishes, the determinant identity makes its linear coefficient nonzero. Pad the forbidden sets to eight residues at each split prime \(\ell\ge17\). This gives sieve dimension four, with CRT remainder \(O(8^{\omega(d)})\). Level \(X^{9/100}\) gives sifting parameter \(11.52>\beta_4=9.0722\ldots\), so the lower-bound sieve supplies admissible \(j\). The fixed congruences on \(q\) leave \(\gg B/(\log X)^3\) choices per phase. The common start may depend on \(q\). [DHR dimension-four sifting limit](https://gauss.math.yale.edu/~ho2/doc/Affine22.pdf#page=29)

For these inputs the two original signed coefficients are equal, with \(|\omega|\gg a_v\). To see the sign, let \(P\) be the original Brun polynomial, \(c_\ell=2/\ell\), and \(z_\ell=c_\ell+y_\ell k_\ell^+(0)\) at allowed positive coordinates. Then \(0<z_\ell<c_\ell\). The box-2 selection is the difference of two evaluations of \(\partial_{13}P\), with box 2 on and off, times the positive fixed \(13\)-factor. On the segment between these evaluations,
\[
\partial_{13}\partial_\ell P\gg\prod_j Q_j\asymp a_v
\qquad(\ell\in\mathcal B_2)
\]
for sufficiently large \(v\), when \(13\) is outside box 2. Indeed, write \(P=\prod U_j-\sum_j E_j\prod_{i\ne j}U_i\), with \(U_j\) the even truncation and \(E_j\) its first omitted elementary symmetric term. After differentiation in the two distinct boxes, the leading term is the product of the two odd truncations and the remaining \(U_j\), times \(1-\sum_{i\ne j_{13},2}E_i/U_i\). The two other terms are nonnegative. The original box bounds give odd truncations \(\gg Q_j\) and \(\sum E_i/U_i<1/2\). Integrating the mixed derivative gives a negative coefficient of magnitude \(\gg a_v\sum_{\ell\in\mathcal B_2}1/\ell\gg a_v\). [Original Brun polynomial and local factors](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)

### Joint-unit lower bound

For each branch and each \(A\ne0\bmod g\), the \(g\)-filter with \(h\equiv AWr^2\bmod g\) returns exactly \(\omega/g\). Its virtual progression has step \(pr\asymp X^{19/100}\) in \(b\), larger than the entire ray interval \(O(H/\sqrt X)\). The native atom is its sole lift, and \(r^2\cdot0=0\).

Removing \(p\mid h\) from that group subtracts one \(pg\)-filter. Its virtual progression has step \(r\). The original absolute word envelope on that progression bounds the subtraction, per branch, by
\[
O_\xi\!\left(\frac{a_vX^\xi}{pg}
                 \left(1+\frac{H}{r\sqrt X}\right)\right)
=\frac{|\omega|}{g}\,O_\xi(X^{-7/300+\xi}).
\]
This holds on the literal rays with their endpoint atoms included. Hence \(U_A=(2\omega/g)(1+O_\xi(X^{-7/300+\xi}))\) uniformly in the nonzero groups, giving the stated ratio. The obstruction concerns grouped row aggregation. Each pair contributes at the scale of its Brun weight, and cancellation among the remaining rows is still open. [Pinned literal endpoints and word envelope](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)

## Replay

Run `sha256sum -c SHA256SUMS`, then `python3 -I -B replay.py | cmp - receipt.txt`.
The fixture evaluates original finite Brun coefficients on both branches,
checks equality atoms and gives a lower bound of two thirds of the
Cauchy–Schwarz factor. It is separate from the asymptotic construction.
Run `python3 -I -B check_charts.py` for the fixed congruence and sieve-bookkeeping checks in the asymptotic construction.

For the lower sieve, padding is possible since every remaining split
prime is at least 17. The padded density is 8/l on split primes and
zero on the omitted primes, with dimension four by Mertens in the
fixed progression 1 mod 4. The absolute CRT remainders summed to
D=X^(9/100) are O(D(1+log D)^7), by 8^omega(d) <= d_8(d) on
squarefree d. They are o(X^(1/10)/(log X)^4). Thus the sieve main
term on the j interval dominates the errors. This argument selects
rows for the obstruction; it does not give simultaneous alignment
of their starts or account for other rows in the same window.
