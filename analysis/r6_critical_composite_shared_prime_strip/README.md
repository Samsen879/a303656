# Shared-row extension of genuine signed composite strip completion

This supplies the native active shared-prime and shared phase branches missing from [#2386](https://github.com/Samsen879/a303656/pull/2386). No extension of the sector, frequency, or conductor ranges is asserted. The complete early-only sum and the Boolean theorem still remain open.

**The composite-strip bound extends to active shared primes at every valuation \(v_p(s)\), with no additional power of \(p\).** The same lift handles the mod-\(27\) phase gate when \(3\mid s\). Thus both coprimality restrictions can be removed from the preceding estimate. The primitive condition \((s,t)=1\), the fixed nonaxial sector, and the frequency ranges remain in force.

In particular the bound still pays all supported early semiprimes through normalized frequency \(X^{11/100}\), and all supported squarefree composites \(f\le X^{2/25}\) through \(X^{7/250}\), now including the shared rows. This holds uniformly for every original real start and separately for \(73,181\bmod216\).

## The exact shared lift

Write \(r=108f\), \(\xi=k/r\), \((k,f)=1\), \(n=6/g\), and \(A=s^2+t^2\). The literal determinant and row coordinate give
\[
sb-tc=n,\qquad x=c/s+nt/(sA).
\]
Use CRT on \(c\bmod sr\). At a prime \(p\), put \(e=v_p(s)\) and \(m_p=v_p(r)\).

- If \(m_p=0\), the local class is \(c=-n\bar t\bmod p^e\).
- If \(e=0\), choose the actual gate residue \(c\bmod p^{m_p}\) and recover \(b\) using \(s^{-1}\).
- If \(em_p>0\), primitivity makes \(t\) a unit. Choose a literal gate residue \(b\bmod p^{m_p}\) and lift it uniquely by
  \[
  c=(sb-n)\bar t\pmod{p^{e+m_p}}.
  \]

These branches give the original classes once each. In particular the reduced-gate normalization stays \(1/r\). The CRT multiplier at \(p^{e+m_p}\) is \(\mu_p=\overline{sr/p^{e+m_p}}\), so the local character at a shared prime is exactly
\[
e_{p^{e+m_p}}(-k\mu_p n\bar t)\,
e_{p^{m_p}}\!\left(k\mu_p(s/p^e)b\bar t\right).
\tag{4}
\]
The remaining factor \(e(\xi nt/(sA))\) stays in the smooth paired weight.

### Active split primes

For \(p\mid(s,f)\), \(m_p=1\). The possible \(b\bmod p\) are the set
\[
G_p(t)=\{\eta i gt+\varepsilon i c:\eta,\varepsilon=\pm1\},
\qquad c=-n/t\bmod p,\quad i^2=-1.
\]
This is a set of literal roots, so a collision contributes once. There are no poles on the primitive \(t\)-classes. Summing the second factor of (4) over this set gives a weight \(W(t\bmod p)\) of absolute value at most four.

After an arbitrary completion twist the local sum is
\[
\sum_{t\bmod p^{e+1}}^*
 W(t\bmod p)e_{p^{e+1}}(jt+a\bar t),
 \qquad a=-k\mu_p n\in(\mathbb Z/p\mathbb Z)^\times.
\]
Its bound is **\(8p^{(e+1)/2}\)**. For even exponent \(e+1=2b\), write \(t=t_0+p^bz\). The inner sum forces \(jt_0^2=a\bmod p^b\), which has at most two unit roots, and each contributes at most \(4p^b\). For odd exponent \(e+1=2b+1\), use the same decomposition with \(z\bmod p^{b+1}\). The sum again forces the same stationary congruence. The extra digit contributes an ordinary quadratic Gauss sum with unit quadratic coefficient \(a\bar t_0^3\), so each root costs at most \(4p^b\sqrt p\). In both cases the gate weight is constant on the lifts because \(b\ge1\).

Thus a shared active prime contributes the same square-root scale \(\sqrt{p^e p}\) as the two coprime factors it replaces. Its normalized active factor can be taken as \(8/\sqrt p\). The previous \( (8+4/\sqrt p)/\sqrt p\) bound still applies at the nonshared active primes.

### The original mod-\(27\) phase

When \(3\mid s\), use (4) with \(p=3\) and \(m_3=3\). The allowed \(b\bmod27\) are tested using \(c=(sb-n)\bar t\bmod27\) and the actual norm residue. They contribute a weight depending only on \(t\bmod27\) with absolute value at most \(27\). Its finite Fourier expansion shifts the additive coefficient and has bounded \(\ell^1\) cost. The composite Kloosterman bound then gives the required modulus-\(s\) square root and \(\sqrt{(kn,s)}\), up to a constant and the usual divisor factor, since
\[
(kn,3^{e+3})\le27(kn,3^e).
\]
The mod-\(4\) gate retains the literal mod-\(8\) phase and evenness conditions. If \(2\mid s\), use (4) at \(2^{e+2}\) with the actual allowed \(b\bmod 4\). The resulting weight is a function of \(t\bmod 4\) with absolute value at most four. Its completed additive expansion has absolute constant cost. The composite Kloosterman bound absorbs the extra factor because \(\gcd(kn,2^{e+2})\le4\gcd(kn,2^e)\) and \(\sqrt{2^{e+2}}=2\sqrt{2^e}\). Auxiliary split primes can share \(s\) or each other. At an ordinary modulus-\(s\) component their conditions expand into additive characters as before, with cost bounded by the weighted count of allowed residues. Auxiliary primes are disjoint from active \(f\) in the original expansion. [Composite Kloosterman bound, Iwaniec, Theorem 4.5](https://books.google.com/books?hl=en&id=BJGDAwAAQBAJ)

The exact signed cofactor derivative and both endpoint transforms are unchanged. The same short-\(t\) completion argument therefore gives
\[
\ll_\epsilon C_0^{\omega(q)}H X^{-3/20+\epsilon}
 K(1+KX^{-1/10})^{1/2}
 \sum_{f\in\mathcal F}\sqrt f\,C_1^{\omega(f)}
                   \prod_{p\mid f}(8+4/\sqrt p),
\]
now without requiring \((s,108f)=1\). Larger conductors and frequencies outside this bound remain in the signed remainder.


## Independent exact replay

Run `python3 verify_lifts.py` and `python3 verify_stationary.py`. The literal lift test checks all admissible phases in each of six physical rows: old 32-lift controls, active-prime 317 shared at valuations two and three together with shared 3, and even-coordinate transformations with genuinely shared 2 at valuations one and three. The stationary test compares the exact cyclotomic polynomials of direct and transformed active-prime sums at exponents two, three and four for every additive twist (25, 125 and 625), with the true split gate root set, and verifies the unit quadratic Gauss magnitude exactly. These are tests of the formulas; the uniform bound is the proof above.
