**The original genus-16 Picard condition is equivalent to one specific rational Kummer class being realized by a rational Jacobian point.** I removed both the sign ambiguity in the rational trace and the 2-torsion ambiguity when lifting the trace back to a Picard preimage. I obtained no literal factor or Gaussian coordinates. **\(T\) and \(C\) remain UNKNOWN.**

### Exact descent on the original curve

Use \(d=X-5^{10}\), \(g(d)=G(5^{10}+d)\), and the fixed sextic \(J(d)\). Set \(F=gJ\), \(a=-F(0)\), \(K=\mathbb Q(i)\), and write \(\mathcal A\) for the Jacobian of \(y^2=-dF(d)\). The original class is \(T=[B-I_+]\), where \(B\) is the branch point \(d=0\). In the monic odd-degree chart \(z=a/d\), let \(\theta\) be the branch-coordinate element, and let \(\tau\) be the rational 2-torsion class from the six roots of \(J\). [Original definition of \(T\) and its Picard condition](https://github.com/Samsen879/a303656/pull/1642/files)

The resulting equivalence is
\[
\boxed{\quad
T\in(1-\sigma)\mathcal A(K)
\iff
[\theta]\in\delta_{\mathbb Q}\bigl(\mathcal A(\mathbb Q)\bigr).
\quad}
\]
Here \(\delta\) is the ordinary odd-degree \(x-\theta\) descent. The right side requires a point in the **actual Mordell–Weil image**. [Schaefer’s odd-degree Jacobian descent](https://doi.org/10.1006/jnth.1995.1044)

**The obstruction that resolves the half-lift.** The rational branch algebra has factors of degrees \(27\) and \(6\), both still fields over \(K\). If \(W=(1-\sigma)E\), then \(\delta_K(W)\) is the restriction of the relative norm of \(\delta_K(E)\). Suppose \(\delta_K(W)\) has a rational representative of square total norm. Its ratio with that relative norm can differ by \(-1\) on either branch factor, up to squares. The ratio must itself have square total norm, so the sign on the odd-degree factor is forced to be \(+1\). Its corestriction from that factor to \(\mathbb Q\) must therefore be a Gaussian norm.

On the degree-27 factor the corestriction for \(T\) has square class \(J(0)\), which is a Gaussian norm. For \(\tau\) the class is
\[
\frac{\operatorname{Res}(g,J)}{J(0)^{27}}.
\]
The exact multiplication determinant gives **\(\operatorname{Res}(g,J)\equiv3\pmod4\)**. The resultant is not a rational Gaussian norm. Consequently both **\(\tau\)** and **\(T+\tau\)** are outside \((1-\sigma)\mathcal A(K)\). If a rational point \(S\) realizes \([\theta]\), then \(S+T=2E\) over \(K\). The error \((1-\sigma)E-T\) is \(0\) or \(\tau\), and the latter is excluded. The same argument for a rational point that becomes twice a \(K\)-point proves injectivity of restriction on the rational Kummer image.

**The sign of the rational trace.** If a Picard preimage exists, its rational trace \(S=(1+\sigma)E\) restricts to the Kummer class of \(T\). The possible rational classes are \([\theta]\) and its product with the sign supported on the degree-six factor. The latter is excluded at the simple \(2\)-adic root \(\gamma\equiv0\pmod2\) of \(J\). At this root \(-\gamma\) is a Gaussian norm by the defining identity \(J=U^2+V^2+d(W^2+Z^2)\), and \(F(0)\) is a Gaussian norm over \(\mathbb Q_2\) since \(g(0)\equiv1\pmod8\). Thus \(\theta=a/\gamma\) is a norm there, while \(-\theta\) is not. The Kummer class of a rational trace is a relative norm, so only \([\theta]\) remains.

## Optional good-reduction consequences

**Any rational Jacobian point realizing the original genus-16 target \([\theta]\) must reduce to a point with 2-primary order exactly \(32\) at \(29\) and exactly \(4\) at \(37\).** Both constraints come from exact good-reduction computations on the original curve. They give a test for proposed rational generators or Picard preimages. **\(T\) remains UNKNOWN.**

| Good prime | \(\mathcal A(\mathbb F_p)_{(2)}\) | Required 2-primary order | Branch factors defining the test character |
|---|---|---:|---|
| \(29\) | \(\mathbb Z/32\oplus(\mathbb Z/2)^3\) | \(32\) | The factors of degrees \(4\) and \(7\) |
| \(37\) | \(\mathbb Z/4\oplus(\mathbb Z/2)^8\) | \(4\) | \(z+24\), \(z+36\), and \(z^4+18z^3+3z^2+z+28\) |

The exact Jacobian counts have 2-primary sizes \(2^8\) and \(2^{10}\). The branch factorizations give 2-ranks \(4\) and \(9\). Evaluating the Kummer characters of every branch 2-torsion generator gives image dimensions \(3\) and \(8\), respectively. In a finite abelian 2-group, this image dimension counts the cyclic summands of order exactly \(2\). Thus there is one larger cyclic summand at each prime. The target words \(20\) and \(423\) lie outside the 2-torsion images, so every point in the target coset has odd coordinate in that larger summand. The actual reductions of \(T\) at these split primes pass both tests. Their doubles and the rational branch 2-torsion class fail both. [Stoll’s Kummer descent](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/98/3/83397/implementing-2-descent-for-jacobians-of-hyperelliptic-curves)

For a reduced Mumford polynomial \(u\) coprime to the branch polynomial, each test is one Legendre symbol of the resultant of \(u\) with the indicated product of factors. This gives two concrete consequences:

- A proposed rank-one generator must pass **both** characters. If it fails either, every multiple and every translate by rational torsion fails that test. More generally, a proposed finite-index subgroup whose character image misses the target can only suffice after an even-index enlargement.
- For a Picard preimage \(E\), the two reductions above each split prime must have **opposite** character values, since \(T=(1-\sigma)E\). Exactly one of the two reductions above \(29\) must have 2-primary order \(32\), and exactly one above \(37\) must have 2-primary order \(4\).

These are restrictions on actual reductions. They neither raise the unconditional Mordell–Weil rank lower bound nor establish global Selmer membership or rational realizability.

## Exact replay and review status

Run `python3 -I -B rank7_theta_trace_corestriction.py` for the main determinant and genus-one controls. Run `python3 -B rank7_theta_good_reduction.py` for the exact branch factor/character computations, taking the Frobenius counts as supplied constants; `gp -fq frobenius_11_29_37.gp` recomputes those counts in PARI/GP. Both Python checks passed at root. PARI/GP was not installed at root; it was run in the originating work environment and needs independent verification. The abstract descent also awaits independent review. This does not realize or exclude the rational Kummer target, and the original T and C remain unknown.
