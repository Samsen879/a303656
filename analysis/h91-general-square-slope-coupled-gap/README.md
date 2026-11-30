The independent height box was too wide. The term \(Zb^2|j|\) can reach order \(Z^{8/3}\), so I withdraw the previous uniform claim on that box. The corrected noncentral criterion is
\[
0<|j|\le\eta Z^{1/3},\qquad b^2|j|\le\eta^3 Z.
\]
The exact identities and the conic gcd bound both survive. The corrected strips cover \(O(\sqrt Z)\) integer multipliers, and the gap around a fixed rational nonslope grows to order \(\sqrt Z\).

### Corrected certificate

Keep \(D=2hr^2\equiv2\pmod{40}\) and the normalized Gaussian support, so every odd prime divisor of \(hr\) is \(1\bmod4\), in particular \(11\nmid hr\). Fix a compact slope range \(0<L\le a/b\le U\). Use a reduced slope \(a/(hb)\) with
\[
w^2=11a^2+100hb^2,\qquad j=hbr-aZ,\qquad F=D(200Z^2+36+11D)-16.
\]
The exact algebra is
\[
\begin{aligned}
 f&=\frac2{hb^2},&
 N&=hb^2\left(\frac{550j^2}{w^3}+\frac9w\right),&
 \delta&=\frac{100hb^2}w,\\
 S&=\frac{2hr(100bZ+11ar)+18a}{w}+\frac{1100aj^2}{w^3},\\
 F&=S^2+E,&
 E&=2f^2N\delta\,j(aZ+j)-f^2a^2N^2-16.
\end{aligned}
\]
In particular \(w^3S\in\mathbb Z\). For \(S\ge w^{-3}\), the strict inequality \(0<|E|<S/w^3\) puts \(F\) between consecutive squares on the \(w^{-3}\)-grid.

Here is the corrected height estimate. Put \(u=j/b,\ t=a/b,\ \omega=w/b,\ n=N/(hb)\). Then
\[
E=800nu(tZ+u)/\omega-4t^2n^2-16,\qquad
n=\frac{550u^2}{\omega^3}+\frac9\omega.
\]
With constants depending only on \(h,L,U\), one has \(S\ge sZ^2\) for some \(s>0\) and
\[
\frac{w^3|E|}{\omega_+^3}
 \le A Z(b^2|j|+|j|^3)+ B(b^3+2bj^2+j^4/b),
 \qquad \omega_+=\sqrt{100h+11U^2}.
\]
For an explicit choice, set \(\omega_-=\sqrt{100h+11L^2}\), \(M=\max(550/\omega_-^3,9/\omega_-)\), \(A=800M(U+1)/\omega_-\), \(B=4U^2M^2+16\), and \(s=100L/\omega_+\). Take \(0<\eta\le1/2\) with \(\omega_+^3(2A+4B)\eta^3<s\). The coupled criterion bounds the first term by \(2A\eta^3Z^2\). Since \(|j|\ge1\), it forces \(b\le\eta^{3/2}\sqrt Z\), and the second term is at most \(4B\eta^3Z^2\).

For \(j<0\), the error is negative once \(tZ+u>0\). For \(j>0\), it is positive at sufficiently large \(Z\). Indeed \(E\ge(1+u^2)[cZu-B(1+u^2)]\) with \(c=800L\min(550/\omega_+^3,9/\omega_+)/\omega_+\), while \(u+1/u\le2\eta Z^{2/3}\). Thus one can take
\[
Z\ge\max\{1,(2/L)^{3/2},s^{-1/2},(1+2B\eta/c)^3\}.
\]

**Centers.** In the normalized family, \(j=0\) is impossible. The conic equation modulo \(8\) forces \(a\) even, and reducedness gives \(hb\mid Z\) at a physical center. Then \(r=aZ/(hb)\) is even. Independently, if parity is relaxed, at \(j=0\) one has \(wS\in\mathbb Z\), \(S/w\ge2LZ\), and \(E=-324a^2/w^2-16\). This gives a center certificate for \(Z>23/L\) with no denominator cutoff.

### Gcd and coverage audit

The conic parametrization constant \(2200h b_0^3\) is valid. For a fixed conic point \((a_0,b_0,w_0)\) and coprime line parameters \(m_0,n_0\), put \(Q=m_0^2-11n_0^2\) and \(J=11a_0n_0-w_0m_0\). The common divisor \(g\) of the three output coordinates divides \(b_0Q,2b_0n_0J,2b_0m_0J\), hence \(b_0\gcd(Q,2J)\). Modulo \(\gcd(Q,J)\),
\[
 w_0^2Q\equiv-1100h b_0^2n_0^2.
\]
Since \(\gcd(Q,n_0)=1\), this proves \(g\mid2200h b_0^3\). The three quadratic forms have no common real zero on the unit circle, so the earlier \(O(B_0)\) count of reduced slopes with \(b\le B_0\) on the compact interval holds.

The corrected strip radius is
\[
\frac{1}{hb}\min(\eta Z^{1/3},\,\eta^3Z/b^2),
\qquad b\le\eta^{3/2}\sqrt Z.
\]
The strips are disjoint by the rational separation bound \(Z/(hb_1b_2)\). Dyadic summation gives total real length \(O(Z^{1/3}\log Z)\). Adding at most one integer per strip gives the corrected \(O(\sqrt Z)\) integer bound. For a fixed reduced \(a_*/b_*\in(L,U)\) failing the conic square test, the distance from \(a_*Z/(hb_*)\) to the union is at least
\[
\frac{\sqrt Z}{2h b_*\eta^{3/2}}
\]
once \(Z^{2/3}\ge2\eta b_*\). This is a gap in certificate coverage.

### Executable controls

I ran this standard-library replay. It checks both signs with Gaussian-supported \(r=41^{320}\), the separate center identity, and a literal failure of the old lattice inequality inside the old box. The last fixture tests the numerical bound and only uses the normalization congruence, without imposing Gaussian support on its \(r\).

See `check.py`.

The old-box control reports \(b=999999999999999989,\ j=9\). The repaired result excludes only the stated normalized multiplier strips. It establishes no new protected \(+25\) witness.

Root independently replayed the exact two-sign controls, separate center and old-box counterexample. Counting bounds concern the union certified by this method, not the entire count of nonexistent or existing witnesses.
