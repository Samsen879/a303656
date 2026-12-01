**The frozen H91 orbit admits a genuine eight-block refinement, and small corrections to any of its sign assignments still cannot produce an anchored square.** The new invariant is the signed Fourier sum of the roots of unity defining the blocks. Its first derivative supplies the carry at the squared modulus. Both have polynomial coefficient bounds in the refinement order, so the proof does not enumerate sign patterns or factor the evaluated Pell integers.

For the frozen \(n=E+St\), \(t\ge0\), let \(b\) be the reduced anchored slope denominator. For each assignment of one sign to each of the eight blocks, form \(m_{\rm good}\) by taking the lcm of the full rational prime powers at which the assigned sign fails in at least one component, away from \(2,3,5\). A genuine anchored square would require
\[
\boxed{m_{\rm good}b^2>2^{n/40}\quad\text{for every eight-block assignment}.}
\]
In particular, for \(b\le2^{n/80}\), all 256 assignments with no internal exceptions fail. The proof leaves open prime-power assignments above this correction bound.

### Fourier certificate for the squared modulus

Put \(\eta=19+6\sqrt{10}\), \(\gamma=\eta^5\), and \(R=\mathbb Z[\sqrt{10}]\). More generally, take any even \(N\mid10n\), let \(u=\eta^{10n/N}\), and write \(D(T)=T^N-1\). For the anchored equation take coprime \(0<a<2b\) and
\[
 A=17600b^2+2ab,\quad B=a(2b-a),\quad C=356ab,\quad H^2=A+B+C.
\]
The square under test is \(Y^2=A u^N+C+B u^{-N}\) with \(Y\in R\) and \(H\in\mathbb Z\). Set \(G=H^2+(A-B)(u^N-u^{-N})/4\).

Assign a sign \(\epsilon(\zeta)\) to each \(N\)-th root of unity, constant on its Galois orbit over \(\mathbb Q(\sqrt{10})\). Define
\[
 J(T)=\sum_{k=0}^{N-1}\left(\sum_{\zeta^N=1}
                   \epsilon(\zeta)\zeta^{-k}\right)T^k,
 \qquad Q(T)=NJ(T)-D(T)T J'(T).
\]
The coefficients of \(J\) are algebraic integers in \(\mathbb Q(\sqrt{10})\), hence in \(R\). Fourier orthogonality gives \(J(\zeta)=N\epsilon(\zeta)\). The derivative of \(Q\) vanishes at every such \(\zeta\), since \(D'(\zeta)\zeta=N\). Thus \(Q\equiv N^2\epsilon(\zeta)\) modulo the square of the corresponding monic factor of \(D\). Both the identity and the divisibility hold over \(R[T]\). In each embedding the coefficients of \(J\) have absolute value at most \(N\).

At \(\mathfrak p\nmid10N\) with \(e=v_{\mathfrak p}(D(u))>0\), the evaluated factors are pairwise coprime. The square equation implies
\[
(HY)^2\equiv G^2\pmod{\mathfrak p^{2e}}.
\]
Indeed \(D(u)=10\sqrt{10}Z_n\gamma^n\) and \(G=H^2+5(A-B)X_nZ_n\sqrt{10}\). If \(e>2h\), with \(h=v_{\mathfrak p}(H)\), then \(v_{\mathfrak p}(G)=2h\) and one factor \(HY\pm G\) has valuation at least \(2(e-h)\). If \(e\le2h\), both \(HY\) and \(G\) have valuation at least \(\min(e,2h)\). Consequently at least one sign satisfies \(H^3Y\equiv\epsilon H^2G\bmod\mathfrak p^{2e}\), including when \(H\) is divisible by the prime.

Let \(m\) include \(m_{\rm good}\) and enough of the bad primes dividing \(10N\) to make \(v_{\mathfrak p}(m)\ge v_{\mathfrak p}(D(u))\) there. The prescribed sign formula then works after multiplication by \(m^2\). Define the centered Laurent polynomial
\[
 R_\epsilon(T)=m^2T^{-N}\Big[
     4H^4 NJ+
     D\big((4H^4+2H^2(A-B))NJ-4H^4TJ'\big)
     \Big].
\]
This is the reduction of \(4m^2T^NH^2G(T)Q(T)\) modulo \(D^2\), shifted back by \(T^{-N}\). It uses \(T^N-T^{-N}\equiv2D\bmod D^2\). At the actual unit it yields
\[
 4N^2m^2H^3Y
 =R_\epsilon(u)+\Omega\big(u^{-N/2}D(u)\big)^2,\qquad \Omega\in R.
\]

Here are explicit bounds for the final size argument. Using coefficient mass from \(|x+y\sqrt{10}|_*=|x|+4|y|\), \(J\) has mass at most \(3N^2\), and \(R_\epsilon\) has mass at most \(128N^3H^4m^2\) with exponents in \([-N,N-1]\). Both embeddings of \(Y\) have magnitude at most \(|H|u^{N/2}\), and \(|u^{-N/2}D(u)|>u^{N/2}/2\). Both embeddings of \(\Omega\) are therefore bounded by \(2^{10}N^3H^4m^2\). Squaring the displayed identity and subtracting the scaled anchored equation gives, after clearing negative powers, a polynomial of degree at most \(4N\) with coefficients in both embeddings bounded by \(2^{90}N^6m^4b^8\). It is nonzero: \(AT^{2N}+CT^N+B\) has simple nonzero roots because
\[
 C^2-4AB=8ab(a^2+24640ab-17600b^2)\ne0.
\]
The quadratic in \(a/b\) has nonsquare discriminant. A Laurent square cannot have those simple zeros. The leading coefficient has nonzero integer norm, so the ordinary polynomial root bound yields the necessary condition
\[
 u\le1+2^{180}N^{12}m^8b^{16}.
\]

### Genuine refinement at \(N=240\)

On the frozen orbit \(24\mid n\), so \(u=\eta^{n/24}\) and the preceding four-block variable is \(u^3\). The old order-40 factors split across orders 40 and 120, and the old order-80 factors split across orders 80 and 240. Each of those four orders has two field-conjugate factors over \(\mathbb Q(\sqrt{10})\). Allow arbitrary signs on these eight factors and, for example, use \(+1\) on the other roots of \(T^{240}-1\).

The bad-prime multiplier can be taken to be the \(2,3,5\)-part of \(|\operatorname{Norm}(D(u))|=1000Z_n^2\). For \(p=2,3,5\), binomial expansion of the Pell power gives \(v_p(Z_n)=v_p(Z_1)+v_p(n)\): raising to \(p\) increases the valuation once, and raising to an exponent prime to \(p\) preserves it. Here the initial valuations are \(1,1,0\), so this multiplier is at most \(36000n^2\). Now \(u>2^{5n/24}\), while if \(m_{\rm good}b^2\le2^{n/40}\) the root bound is at most \(1+2^{180}240^{12}(36000n^2)^8 2^{n/5}\). The latter is smaller for \(n\ge2^{20}\), which includes every frozen \(n\). This proves the stated threshold.

### Exact frozen controls

At the actual \(t=0\), primes **4481 and 63361 lie in the same old \(+\) block in the selected components**, but have new orders 40 and 120. Thus assigning \(+\) at order 40 and \(-\) at order 120 is a genuine refinement on the frozen input. Prime 264961 supplies an order-240 control. In all six components the uncorrected \(NJ\) fails modulo \(p^2\), and the derivative term restores the prescribed residue. I also reran the nine protected positive identities, 47 negative checks and the \(e=73\) valuation check.

The following standard-library replay uses the literal frozen \(E\). It checks the refined block locations, compares both interpolation formulas at \(p^2\), and substitutes the signed values into the original modular square equation.

Run `python3 -I -B check.py`. Root exact finite replay passed; independent theorem audit pending.
Run `python3 -I -B h91_crossphase.py` for the protected regression.
