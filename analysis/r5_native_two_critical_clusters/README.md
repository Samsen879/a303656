# Two unconditional critical clusters at ordinary height

**Two separated clusters are possible unconditionally at \(K=100L\).** On an unbounded sequence of layers \(L\), one ordinary-height #93 target has a common rotated base \(P^\star\) and two clusters of primitive critical seeds on each edge. In the exact normalized coordinate
\[
\xi=64K^2(K+1)q/S-K,
\]
the clusters lie in \(o(1)\)-neighborhoods of \(1/3\) and \(2/3\). Each contains at least \(\exp(10^{-75}(\log K)^2/\log\log K)\) distinct \(q\)'s, with no duplication across the edges. The largest normalized gap of the certified set, including the endpoints, is \(1/3+o(1)\).

The new ingredient is an explicit composite Gaussian carrier on each edge. The carriers have exact divisibility roots and cost \(4\log(25)L+o(K)\) together. The proof uses no growing-conductor prime estimate.

### Exact carriers and height budget

Use the [#93 lift](https://github.com/Samsen879/a303656/pull/93/files), with \(A=9^L,\ B=25^L,\ D=12B-3A,\ E=A+10B,\ h=D-5,\ F=B-2A\). Write \(f_j=\overline{(-3+i)}Q_j\), \(\Delta=h^2+20E\), and \(\alpha_1=\Delta-100+20(h+10)i\). Then
\[
20f_1=(10y-h)^2-\alpha_1,\qquad
20f_2=(10y-h+10i)^2-\Delta .
\]
Set \(a_0=\lfloor(144\sqrt2/5)K^2\rfloor,\ a=3a_0v,\ b=3v+1\), and define
\[
C_1=40Fa^2-20ab-b^2+2a(h+10)b\,i,\qquad
C_2=40Fa^2-b^2+2a(h+10)b\,i.
\]
These are the square defects of \(a(h+10+10i)+ib\) and \(a(h+10)+ib\), respectively, against \(a^2\alpha_1\) and \(a^2\Delta\). Once \(a\) is invertible modulo \(C_j\), the displayed squares give explicit roots for \(C_j\mid Q_j(y)\). This works over the full composite modulus.

Here is the simultaneous coprimality argument. The norm polynomials \(N(C_1(v)),N(C_2(v))\) have degree four, value \(1\) at \(v=0\), and nonzero resultant. Indeed, away from \(a=0\), put \(\lambda=b/a\). A common complex root would make one of
\[
40F-20\lambda-\lambda^2\pm 2i(h+10)\lambda
\]
and one of
\[
40F-\lambda^2\pm 2i(h+10)\lambda
\]
vanish. Subtraction forces \(\lambda=0\), which is impossible since \(F>0\). At \(a=0\), both norms are \(1\).

Let \(\mathcal H\) be the product of the old base and bank norms. At primes dividing \(10a_0F(h+10)DE\mathcal H\) or the resultant, exclude the roots of either norm polynomial. There are at most eight forbidden residues per prime and residue zero is always allowed. This fixed bad-prime product has logarithm \(O(K)\), hence \(r=O(K/\log K)\) distinct prime factors. Inclusion–exclusion gives density at least \(9^{-r}\) and interval-count error at most \(9^r\). It therefore finds \(v\ge K\) with \(\log v=o(K)\). The resulting two norms are coprime to each other and to the old preload. They are also coprime to \(ab(h+10)\). Thus both carriers are primitive Gaussian integers, and their congruences are literal integer progressions of periods \(N(C_j)\).

Each norm is \(B^2\exp(o(K))\). The joint root period has logarithm
\[
(4\log25/100+o(1))K<(\log2/4)K.
\]
It fits inside the actual window \([13Y/16,7Y/8)\), \(Y=2^{K/4}\). There \(2^K\le S<2^{K+1}\) and \((25B)^{16}\le n<A^{32}\) for large \(L\).

### Synchronization and simultaneous primitivity

I read the earlier rotated-base construction and checked its growing-modulus synchronization. It also permits a shrinking interval. Use the four fixed compatible Gaussian primes for the base and write \(\beta>0\) for the small angle obtained by pigeonholing their exponent box of side \(N\). With \(u=(8\sqrt{1-\cos\beta})^{-1}\), pigeonholing and Baker–Wüstholz give \(cN^4\le u\le N^{10^{36}}\) eventually. The fixed prime pool has positive natural density by fixed-extension Chebotarev. Its nonempty sign pattern is witnessed by \(4261=65^2+6^2\), which I checked by modular exponentiation. Thus the report's \(r_0=\lfloor\log N/(100\log\log N)\rfloor\) bank primes per edge give \(Q=100\operatorname{lcm}(p_j-1)\le N^{1/20}\) eventually. [Baker–Wüstholz bound, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf) · [Thorner–Zaman, fixed-extension specialization](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf)

For \(m\asymp u^{7/20}\), the second-derivative estimate for \(h_0u/(Qm)\) gives normalized exponential-sum error
\[
O\!\left(\sqrt{h_0/Q}\,u^{-1/40}+\sqrt{Q/h_0}\,u^{-13/40}\right).
\]
With Erdős–Turán cutoff \(\lfloor QN^{1/40}\rfloor\), the discrepancy multiplied by \(Q\) is \(O(N^{-1/40})\). This hits a window of half-width \(N^{-1/100}\) about \(Qj+100+1/3\) in \(u/m\). The exact reciprocal-angle coordinate differs from \(u/m\) by \(O(m/u)\). Hence \(K=100(\Omega j+1)\) exactly, and the original cluster has \(\xi=1/3+o(1)\). This checks the order of operations: the bank primes and \(\Omega\) are fixed before selecting \(m\), and then \(L\) is fixed before constructing the composite carriers. [Graham–Kolesnik, second-derivative estimate](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf)

The old sign-grouped banks give \(\exp((1/100+o(1))(\log N)^2/\log\log N)\) rotations on each edge with endpoint phases \(O(N^{-s})\), where \(s=2\cdot10^{36}+4\). Multiplying the denominators by \(C_j\) adds a phase in the same direction as the base-to-endpoint angle. Its magnitude is \((6/5+o(1))/a_0\), while the derivative of \(\xi\) in angle magnitude is \((8\sqrt2+o(1))K^2\). The displacement in \(\xi\) is therefore \(1/3+o(1)\).

For one chosen seed from each of the four menus, a prime \(\ell\ge7\) dividing the gaps forbids at most six parameter residues. To see this, write \(W\bar Z=u_0+i v_0\) for a base and endpoint denominator pair. On the first edge a common chord divisor must annihilate \(u_0-(2t+3)v_0\), giving at most two roots. On the second it must annihilate \(5u_0+(5y-h)v_0\), giving at most one. If \(v_0=0\bmod\ell\), the unit \(u_0\) excludes a root. The only possible shared gap prime is \(7\), so the six-root bound remains admissible. At \(3\), the old rotations are \(\pm1\), the new carriers are \(-1\bmod3\) and thus rotate trivially, and \(t\equiv2z^2-z+1\ne0\bmod3\) for \(y=10z\). Odd norms preserve the raw chord parity.

For \(r_g\) gap primes, the density for any such four-tuple is at least \(\binom{r_g+6}{6}^{-1}\), with interval-count error at most \(7^{r_g}\). The physical window contains exponentially more progression parameters than this error requires. Averaging the four-tuples produces one \(y\) retaining a polynomial fraction of **each** menu. Unique factorization, disjoint carrier supports, and the private base support exclude ideal cosine collisions after discarding identity switches. Those cosines have denominators dividing the joint norm product, so the \(O(1/y)\) physical error cannot cancel their spacing. The polynomial sieve loss leaves the stated \(10^{-75}\) count in all four menus.

### Offline positive and negative control

At \(L=83,\ K=8300\), this replay uses the Round 4 base \(W=93906+i\) and the new carriers. On both edges it gives primitive critical points at \(\xi\approx0.607617\) and \(0.274241\), with four distinct actual \(q\)'s. This base has the opposite angular sign to the asymptotic choice, so the carrier shifts downward. Replacing \(C_j\) by \(iC_j\) preserves integral norm rotation and chord primitivity but moves both chords out of the critical band.

## Reproducibility and scope

The base-to-endpoint ideal reciprocity yields \(\xi=K^2(K+1)/u_m^2-K+o(1)\). With \(u_m=K+1/3+o(1)\) this tends to \(1/3\); the carrier shift then gives the second cluster at \(2/3\). For the primitiveness sieve, rotated endpoints coincide modulo a gap prime only if \((Q-P)u_0+i(Q+P)v_0=0\), where \(u_0+i v_0=W\bar Z\) is a unit. Taking the real component gives the first-edge displayed condition, and taking it after multiplying by \(\overline{(-3+i)}\) gives the second-edge condition.

Run `python3 verify.py` without optimization. The finite example verifies four distinct actual critical chords with the disclosed opposite orientation. This is an asymptotic result on constructed targets on an unbounded subsequence, not predetermined targets, a full fine mesh, or a claim that the composite carrier factors have base-6-axis provenance. No GRH hypothesis is used.
