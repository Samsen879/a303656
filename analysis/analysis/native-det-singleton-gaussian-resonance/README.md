# Bound both native singleton packet terms by Gaussian lattice packing

Both singleton packet terms are \(o(Y/\log X)\), with full coprimality and both unit exclusions, for reduced determinant conductors
\[
1\le f\le X^{213/500-\eta},\qquad 0<\eta<213/500.
\]
The exponent \(213/500=.426\) comes from counting the active-prime resonances in a Gaussian congruence lattice. This keeps the two original packet bands, the same endpoint weight inside the literal physical window, and the smooth cutoffs inside the original direction box.

### Separate the passive prime with a controlled error

Write \(a=fg,\ A=aM,\ R=\sqrt{X/49}\). On each direction row let \(z\equiv v_*\bmod M\) and \(bz\equiv J\bmod f\). Recombining the primitive determinant frequencies gives the exact singleton weight
\[
\frac1a\sum_{v\equiv v_*\ (M)}
 W_{a,b}(v)c_f((z-v)/M).
\]
Here \(1/a\) is the normalization **before** inserting the packet reads. Grouping \(k_0\bmod fM\) gives \(M/A\) after the sum over lifts modulo \(M\) imposes the low progression. The remaining primitive residue sum is \(c_f\).

For the term \(C_pU_q/q\), keep the fixed passive gate \((q,fMJ)=1\). The other passive exclusions are \(q\mid g\) and \(b+a\omega_q\equiv0\bmod q\). The second implies \(q\mid a^2+b^2\). These are nonzero integers of polynomial size, so they exclude only \(O(1)\) primes in the passive band, of total reciprocal weight \(O(X^{-.27})\). The same argument applies with the axes exchanged. Thus the passive weight can be replaced by a bounded coefficient independent of \(a,b,v\), at cost \(O_\epsilon(YX^{-.27+\epsilon})\). This step also allows bounded packet weights independent of the direction coordinates.

For that error bound, the recombined active read satisfies \(\sum_\ell|C_\ell(v)|\ll1\). Every active hit divides
\[
(J-bv+a^2)^2+a^2(v+b)^2=a^2m(v),
\]
a positive integer \(O(X^2)\) on the preserved endpoint support. The reciprocal backgrounds have bounded sum. Also \(\sum_{v\equiv v_*(M)}|c_f((z-v)/M)|\ll\tau(f)(H+f)\) on the supported interval of width \(H\asymp Y/R\). Since \(f\le X^{.426}\ll H\), the bound per direction row is \(O_\epsilon(X^\epsilon Y/X)\). The same argument on intermediate Möbius rows pays \(e>E\) or \([e,d]>E\), including large \(d\mid J\), at cost \(O_\epsilon(YX^\epsilon/E)\) after summing the harmonic conductor weight.

### Active-prime completion and lattice count

For the remaining singleton with active prime \(\ell\), let \(0<i<\ell\) and
\[
\Delta=fMi-k_0\ell,\qquad
\xi=-\Delta/(fM\ell).
\]
For fixed \(f,\ell\), each integer \(\Delta\) determines at most one pair \((k_0,i)\), by reduction modulo \(\ell\) followed by the defining equality. Also \(\Delta\ne0\). The original endpoint smoothing restricts the sum to \(|\Delta|\ll T\), where \(T=X^\delta f\ell/R\) and \(\delta>0\) can be arbitrarily small. If the strip has radius less than one, it is empty. Otherwise the number of pairs is \(O(T)\), with constants absorbing the logarithmic factors.

On the small Möbius terms write \(j_0=[e,d]\) and use \(g=g_*+Mj_0x,\ b=b_*+Mey\). Joint direction completion uses \(x\bmod\ell\) and \(y\bmod f\ell\). For the dual indices \(G,B\), direction smoothing permits \(|G|\ll Tj_0,\ |B|\ll Te\) with an arbitrarily small power loss. The active complete factor is a Kloosterman sum times \(\ell I_\ell-1\), where
\[
I_\ell=\mathbf1_{\Delta\equiv B/e+\omega_\ell G/j_0\,(\ell)}.
\]
The \(-1\) is the actual exclusion of nonunit \(g\). The shifted inverse denominator still runs only over units. Including the Kloosterman factor at \(f\), the complete bound before this multiplier is \(O_\epsilon(X^\epsilon\sqrt{f\ell})\). [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

For the resonant term, map the dual pair injectively to
\[
(U,V)=((\Delta e-B)j_0,\,eG).
\]
Every image satisfies \(U\equiv\omega_\ell V\bmod\ell\). A nonzero difference of two such lattice points has squared length at least \(\ell\), since its positive squared length is divisible by \(\ell\). Packing in the box of radius \(O(Tej_0)\) gives
\[
O\!\left(1+\frac{T^2e^2j_0^2}{\ell}\right)
\]
resonant pairs per \(\Delta\). This includes the nonzero resonances above the first-simultaneous-resonance cutoff.

The product of the two progression lengths is \(O(R^2/(fej_0))\). The two completion normalizations and the active packet factor are \(1/(f\ell^3)\) together. The endpoint transform divided by \(A\) is bounded, with derivatives on the direction scales costing powers of \(\log X\). Combining these facts and counting \(O(T)\) values of \(\Delta\) gives
\[
\begin{array}{ll}
\ell I_\ell:&
O_\epsilon\!\left(X^\epsilon\left[
 \dfrac{R}{\sqrt{f\ell}\,ej_0}
 +\dfrac{f^{3/2}\sqrt\ell\,ej_0}{R}\right]\right),\\[6pt]
-1:&O_\epsilon\!\left(X^\epsilon\dfrac{f^{3/2}\sqrt\ell}{R}\right).
\end{array}
\]
Summing the active prime up to \(X^{.29}\) and the selected conductors \(\mathcal F\) yields the reusable bound
\[
O_\epsilon\!\left(
 X^{.645+\epsilon}\sum_{f\in\mathcal F}f^{-1/2}
 +X^{-.065+\epsilon}E^3\sum_{f\in\mathcal F}f^{3/2}
 +\frac{YX^\epsilon}{E}\sum_{f\in\mathcal F}\frac1f
 +YX^{-.27+\epsilon}\right).
\]
In the second term \(E^3\) bounds the sum of \(ej_0\) for \(e,j_0\le E\), up to the divisor bound for \(J\). With \(F=X^{.426-\eta}\) and \(E=X^{\eta/4}\), the two completed contributions have exponents at most \(.858-\eta/2\) and \(1-7\eta/4\). All four errors are \(o(Y/\log X)\) for sufficiently small \(\epsilon\).


### Replay

Run `python3 -I -B replay.py`. Proposed signed bound for singleton conductors f through X^(213/500-eta) with full coprimality and preserved unit gates. Exact replay includes a native passive gate failure and a nonzero active resonance. Mixed larger conductors and Boolean lower bound remain open.
