# Pay the full coprimality tail for small native mixed conductors

The large-coprimality remainder can be paid, including large \(d\mid J\). Recombining the primitive determinant frequencies gives a Ramanujan-weighted sum over the original \(v\)-window. At each of its points, every packet-prime hit divides one nonzero integer of size \(O(X^2)\). This gives a uniform bound even on the intermediate Möbius rows where the determinant quotient is rational.

Combined with the small-multiplier estimate, this controls the **full coprimality expansion** of the mixed packet term for \(2\le f\le X^{43/200-\eta}\), for every fixed \(0<\eta<43/200\). The result uses the previous smooth direction cutoffs and the original physical window and packet bands.

### Recombine before taking absolute values

Keep \(a=fg\), \(A=aM\), \(a,b\asymp R=\sqrt{X/49}\), and \(J=(t-s)/196=o(R)\). For the outer Möbius expansion retain \((b,f)=1\), \((f,J)=1\), and the packet conditions \((pq,aMJ)=1\). Let \(z\) be the simultaneous solution of
\[
z\equiv v_*\pmod M,\qquad bz\equiv J\pmod f.
\]
This reduced address exists on every intermediate row. For any real packet frequency \(\alpha\), the exact identity is
\[
\frac1A\sum_{\substack{k_0\in\mathbb Z\\(k_0,f)=1}}
e(k_0z/(fM))\,\widehat W_{a,b}(k_0/(fM)-\alpha)
=
\frac1a\sum_{v\equiv v_*\ (M)}
W_{a,b}(v)e(\alpha v)c_f((z-v)/M).
\]
To see this, group \(k_0\) modulo \(fM\) and apply Poisson on each translate. The finite sum over lifts modulo \(M\) imposes \(v\equiv z\bmod M\). The remaining primitive sum modulo \(f\) is \(c_f\), with normalization \(M/A=1/a\). Use the full frequency sum for this identity, before the short-strip truncation.

Summing the two packet frequency indices now restores exactly the product \(C_p(v)C_q(v)\), where
\[
C_\ell(v)=U_\ell(b)
 \left(\mathbf1_{v\equiv r_\ell(b)\,(\ell)}-\frac1\ell\right).
\]
Thus both unit exclusions and both centering terms remain in the estimate.

For any \(v\) in the support of the same physical endpoint weight, define
\[
N_{a,b,v}=(J-bv+a^2)^2+a^2(v+b)^2=a^2m(v).
\]
This is a positive integer \(O(X^2)\), even when \((J-bv)/a\) is rational. Each allowed packet hit forces
\[
J-bv+a^2\equiv \omega_\ell a(v+b)\pmod\ell
\]
and hence \(\ell\mid N_{a,b,v}\). Only \(O(1)\) distinct primes above \(X^{.27}\) can divide this integer. The reciprocal backgrounds in the two fixed logarithmic bands have bounded sum. Consequently,
\[
\sum_{p,q}|C_p(v)C_q(v)|\ll 1
\]
pointwise, with the original packet gates and bounded packet weights.

### Large-divisor budget and resulting range

The \(v\)-progression inside the endpoint window has length \(O(H)\), with \(H\asymp Y/R\). From \(c_f(t)=\sum_{r\mid(f,t)}r\mu(f/r)\), its absolute Ramanujan sum over that progression is \(O(\tau(f)(H+f))\). After the \(1/a\) factor, the bound per direction row is \(O_\epsilon(X^\epsilon Y/X)\) for \(f\le X^{.215}\) and \(Y\ge X/(\log X)^C\).

In the exact expansion, \(e\mid(g,b)\), \(d\mid(g,J)\), and \(j_0=[e,d]\). The number of rows for fixed \(f,e,d\) is \(O(X/(fej_0))\). Indeed, \(b\) is a multiple of \(e\) and \(g\) is a multiple of \(j_0\). A nonempty row has \(j_0\ll R/f\), so the interval counts absorb the integer endpoint terms. Also \(e>E\) implies \(j_0>E\). The contribution from the complement of \(e,j_0\le E\), for any set \(\mathcal F\) of eligible conductors, is therefore
\[
\boxed{\quad
|\mathcal E_{\rm large}(\mathcal F;E)|
\ll_\epsilon \frac{Y X^\epsilon}{E}
                 \sum_{f\in\mathcal F}\frac1f .
\quad}
\]
The divisor sum uses \(\sum_{e:\,[e,d]>E}1/(e[e,d])\ll (\log X)/E\) and \(\tau(J)\ll_\epsilon X^\epsilon\). In particular, a large divisor of \(J\) costs no additional progression error.

For the full range \(f\le X^{43/200-\eta}\), take \(E=X^{\eta/4}\). In the small-multiplier estimate, the simultaneous-resonance condition has a power margin since \(f\sqrt D\,E^2/\sqrt X\le X^{-\eta/2}\). The three earlier budgets, after summing conductors, are at most \(X^{359/400+\epsilon}\) in total. Thus the full mixed term in this range is
\[
O_{\eta,\epsilon}\!\left(
X^{359/400+\epsilon}+Y X^{-\eta/4+\epsilon}
\right)
=o(Y/\log X)
\]
for sufficiently small \(\epsilon\). The small-multiplier bounds retain their separate conductor sums, and the displayed tail adds only a harmonic sum over the selected conductors. This closes the coprimality issue for this mixed sector. The larger conductors, singleton packet terms, and Boolean pair lower bound remain open. [Native determinant construction, #1819](https://github.com/Samsen879/a303656/pull/1819).


### Replay

Run `python3 -I -B replay.py`. The result depends on the small-multiplier estimates in #1990, pending independent analytic audit. Ramanujan recombination restores centered packet factors whose actual hits divide a single nonzero integer, even for rational intermediate Möbius rows. Root exact replay passed. The proposed full mixed-sector bound is restricted to f <= X^(43/200-eta); singleton terms, larger conductors, and Boolean lower bounds remain open.
