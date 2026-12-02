**The multiplicity of a prime in the literal \(W_0\) is governed by a single \(p\)-adic distance.** This separates large order already present modulo \(p\) from large order produced by deep cancellation at a smaller prime. The latter requires agreement with a specific irrational \(p\)-adic number attached to the fixed trace root. I verified the distinction on three removed factors at the literal index. No new factor of \(W_0\) was identified, so its two-square status remains open.

### Exact multiplicity formula

Keep \(E=20(R+MK)\), \(\epsilon=19+6\sqrt{10}\), and \(N=t+2=DW_0\) unchanged. For a prime \(p\mid W_0\), work in \(A_p=\mathbb Z_p[\sqrt{10}]\), with valuation given by the minimum of the two coefficient valuations. Put \(x=\epsilon^E\) and
\[
P(X)=X^4+356X^3+3286X^2+356X+1.
\]
The identity \(P(x)=2000x^2 N\) gives a root \(x\bmod p\). The literal residual is coprime to \(2\cdot5\cdot7\cdot23\cdot71\). Away from these primes the root is simple. Indeed, \(P(X)=X^2g(X+X^{-1})\), where \(g(S)=S^2+356S+3284\), and the discriminant of \(g\) and its evaluations at \(\pm2\) have no other prime factors.

Let \(\alpha\) be the unique root of \(P\) lifting \(x\bmod p\). Conjugation \(\sqrt{10}\mapsto-\sqrt{10}\) sends \(\alpha\) to \(\alpha^{-1}\), by reciprocity of \(P\) and uniqueness of the lift. Let \(d=\operatorname{ord}_p(\epsilon)\) and define
\[
r_p=v_p(\epsilon^d-1),\qquad
\kappa_p=\frac{\log(\alpha^d)}{\log(\epsilon^d)}.
\]
Both logarithms are in the \(\sqrt{10}\)-line, so their ratio lies in \(\mathbb Q_p\). This also holds when \(A_p\) splits, by using the two inverse components. Then
\[
\boxed{\quad v_p(W_0)=r_p+v_p(E-\kappa_p),\qquad
\operatorname{ord}_{p^{v_p(W_0)}}(\epsilon)
=d\,p^{\max(0,v_p(E-\kappa_p))}.\quad}
\]

For the first equality, the simple root gives \(v_p(N)=v_p(x-\alpha)\). Raising \(x/\alpha\equiv1\bmod p\) to \(d\), a \(p\)-adic unit, preserves that valuation. The odd-prime logarithm on principal units preserves it as well, giving the valuation of \(E\log(\epsilon^d)-\log(\alpha^d)\). For the second equality, the binomial expansion gives \(v_p(\epsilon^{dk}-1)=r_p+v_p(k)\). The same first formula computes the **raw** valuation \(v_p(N)\) at removed primes, where \(v_p(D)\) must then be subtracted.

The ratio \(\kappa_p\) is irrational over \(\mathbb Q\). A rational ratio would imply an algebraic relation \(\alpha^{db}=\epsilon^{da}\) for integers \(a,b\) with \(b\ne0\), by injectivity of the logarithm on principal units. In a common normal closure, take an automorphism fixing \(\sqrt{10}\) and switching \(\sqrt{71}\). It sends the trace of \(\alpha\) from one of \(-178\pm20\sqrt{71}\) to the other. At a real embedding, the corresponding roots have distinct absolute values, since their trace magnitudes are distinct and exceed two. The asserted power relation would force equal absolute values. Irrationality excludes exact equality but supplies no quantitative bound on \(v_p(E-\kappa_p)\).

### What this says about the large-order block

The previously proved order threshold \(10^{112}\) now gives an explicit alternative for a full prime power in that block:

- If its tame order \(d\) already exceeds \(10^{112}\), then \(p>10^{112}-1\).
- If \(p+1\le10^{112}\), the high order must come from positive precision \(j=v_p(E-\kappa_p)\) satisfying
  \[
  p^j(p+1)>10^{112}.
  \]

Thus a quantitative bound on this **branch-specific** distance for small primes would turn the prime-power result into a prime-size restriction. For a supplied inert divisor, the same distance gives the decisive parity \(r_p+v_p(E-\kappa_p)\bmod2\). Neither implication fixes the splitting type without additional information about the divisors of \(W_0\).

### Literal controls

All three controls use \(b=0\), have \(r_p=1\), and are already removed from \(W_0\).

| Prime | Exact tame order \(d\) | \(\kappa_p\bmod p\) | \(E\bmod p\) | Exact \(v_p(N)\) |
|---:|---:|---:|---:|---:|
| 73 | 74 | 59 | 59 | 2 |
| 1319 | 659 | 11 | 11 | 2 |
| 4909 | 4910 | 3389 | 4680 | 1 |

In particular, \(1319\) is inert in the Gaussian integers, but its matching first digit raises the raw valuation to the even value two. At \(4909\) the first digit already separates the two principal units. The standalone script `check.py` lifts the fixed quartic root through \(p^3\), checks exact order and raw valuation independently, and returns:


Run `python -I -S check.py`. The three literal controls were independently replayed with original quartic Hensel steps; the computed local ratios at those removed factors do not determine any unknown residual factor.
