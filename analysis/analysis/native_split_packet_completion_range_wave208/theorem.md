The two-split-packet construction forces a true unmarked norm, but the termwise Weil completion used in the shared-modulus argument cannot certify a main-order pair lower bound for these packets. The exact modulus is \(aD\), where \(a\) is the fixed Gaussian direction coordinate and \(D\) is the packet product. Shortening \(a\) by a fixed power also removes the main-order zero-mode mass. This gives a range barrier for that proof method. The signed packet average remains open.

### Exact packet condition

Use the native labels \(s,t\) and write
\[
m=(n-s)/49,\qquad h=(t-s)/49=4J,\qquad R=\sqrt{X/49}.
\]
On the Gaussian determinant lattice \(au+bv=J\),
\[
m=(u+a)^2+(v+b)^2,\qquad
m-h=(u-a)^2+(v-b)^2.
\]
This is the underlying construction in [the one-direction sieve, #1819](https://github.com/Samsen879/a303656/pull/1819).

Take distinct split primes \(p,q\) from the disjoint bands \((X^{.27},X^{.28}]\) and \((X^{.28},X^{.29}]\), respectively, and put \(D=pq\). Choose \(\omega^2\equiv-1\pmod D\). On the determinant lattice the following equivalence is exact:
\[
u+a\equiv\omega(v+b)\pmod D
\quad\Longleftrightarrow\quad
(b+a\omega)(v+a\omega)\equiv J\pmod{aD}. \tag{1}
\]
Indeed, the product minus \(J\) equals \(a[\omega(b+v)-u+a\omega^2]\). The calculation allows \((a,D)>1\). With \((J,aD)=1\) and \(b+a\omega\) a unit, (1) prescribes a single \(v\)-class modulo \(aD\). On a fixed low-modulus progression of step coprime to \(aD\), its index still has exact period \(aD\). In particular, \(\operatorname{lcm}(a,D)\) can lose a required digit.

Every hit of (1) gives two positive true norms in the physical window, with \(D\mid m\). Both packet factors are below any fixed positive multiple of \(\sqrt X\), and \(m/D\ll X^{.45}\). Thus the left norm has no prime above the original square-root-scale mark threshold. Packet multiplicity alone is bounded by two per \(m\) for large \(X\). There are at most three distinct primes above \(X^{.27}\) dividing \(m\ll X\), and the two packet bands are disjoint. This does not bound Gaussian representation multiplicity.

### Where completion crosses the main term

For fixed \(a,D,\omega,J\), put \(Q=aD\). In a rectangle of \(B\) allowed \(b\)-values and \(V\) allowed \(v\)-values, each on a progression of step coprime to \(Q\), assume \(B,V\ll Q\) and \((J,Q)=1\). Completion gives
\[
\#\{\text{hits of (1)}\}
 =BV\,\frac{\varphi(Q)}{Q^2}+O_\epsilon(Q^{1/2+\epsilon}).
\]
The two nonzero frequencies use the composite Weil bound with \(\gcd(k,\ell,Q)^{1/2}\). For \(d\mid Q\), the sum of absolute interval Fourier coefficients over nonzero multiples of \(d\) is \(O((Q/d)\log(2Q))\), by the geometric-sum bound. Expanding the gcd weight over its divisors gives the claimed error. The same calculation with one zero frequency uses the other zero coefficient \(B\) or \(V\) and \(\sum_{d\mid Q}d^{-1/2}\). Only the joint zero frequency enters the displayed main term. [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

Now allow \(a\asymp X^\rho\), \(0\le\rho\le1/2\), and keep \(b\asymp R\) on the original branch with \(J=o(R)\). The exact physical endpoints are imposed by
\[
\frac{x-s}{49}
<
S+2J+\frac{J^2}{S}+
 \frac{S}{a^2}\left(v-\frac{Jb}{S}\right)^2
\le \frac{x+Y-s}{49},\qquad S=a^2+b^2.
\]
This implies \(B\ll R\) and \(V\ll a+1\) even in the containing rectangle for the longest window. If \(D\asymp X^\lambda\), the zero mode per \(a\) is at most \(O(R/D)\). For the termwise completion budget to be power-smaller than even this optimistic main term requires
\[
\frac{\rho+\lambda}{2}<\frac12-\lambda,
\qquad\text{or equivalently}\qquad
\rho+3\lambda<1.
\]
For comparable axes this gives \(\lambda<1/6\). For the proposed packets \(\lambda\ge .55\), no \(\rho\ge0\) satisfies the condition. At comparable axes the error budget exceeds the main-term scale by at least \(X^{.575}\) in exponent. This comparison concerns the available error bound, not a lower bound on the actual discrepancy.

Shortening \(a\) by a fixed power has a second cost. Summing the zero-mode ceiling over \(a\asymp X^\rho\) and all packets gives \(O(X^{1/2+\rho})\), since \(\sum_D1/D=O(1)\). For fixed \(\rho<1/2\), this is \(o(Y/\log X)\) throughout the original \(Y\ge X/(\log X)^A\) regime, even before imposing the split-direction sieve. A main-order lower bound by this construction therefore needs a signed average of the nonzero frequencies across packet addresses at essentially full direction scale. The fixed-packet completion leaves that average untreated.

### Exact native controls

This replay uses the same two actual labels for both controls and checks both norm identities and the physical residue gates. The second case changes \(v\) by a multiple of \(\operatorname{lcm}(a,D)\) and loses the packet, while preserving both true norms and all three low residue gates. The examples test the congruence and its period. The small packet primes are finite controls for the identity.

Run `python3 -I -B check.py`. Exact native shared-factor control passed; independent proof audit pending. Range barrier is for termwise completion and upper bounds, not the actual discrepancy.
