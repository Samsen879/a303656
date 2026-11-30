**Bugeaud–Laurent gives a uniform valuation bound for the literal cofactor, but its explicit constant cannot turn the \(10^{112}\) prime-power order result into a prime-size result.** The gap is visible directly in their formula. By contrast, a branch-specific check needs at most **30 extra \(p\)-adic digits**, beyond the base unit’s initial depth, for any supplied divisor in the range of interest.

### Explicit two-logarithm bound

Keep \(E=20(R+MK)\), \(\epsilon=19+6\sqrt{10}\), and \(W_0\) unchanged. For any \(p\mid W_0\), let \(\alpha\) be the root of
\[
X^4+356X^3+3286X^2+356X+1
\]
on the branch \(\alpha\equiv\epsilon^E\bmod p\). Write \(d=\operatorname{ord}_p(\epsilon)\), \(r_p=v_p(\epsilon^d-1)\), and \(j_p=v_p(E-\kappa_p)\). The exact formula from the previous step gives \(v_p(W_0)=v_p(\epsilon^E-\alpha)=r_p+j_p\).

Apply Bugeaud–Laurent, Theorem 3, directly to \((\epsilon,\alpha)\) with exponents \((E,1)\). The residue subgroup parameter is \(g=d\), since \(\bar\alpha=\bar\epsilon^E\). The local residue degree \(f\) is \(1\) in the split \(\sqrt{10}\) case and \(2\) otherwise. The global degree is \(8\): the trace field of \(\alpha\) is \(\mathbb Q(\sqrt{71})\), and the norm of the quadratic discriminant of \(\alpha\) over that field is \(4000\cdot2576=10304000\), a nonsquare. This rules out both a quadratic \(\alpha\) and \(\mathbb Q(\alpha)=\mathbb Q(\sqrt{71},\sqrt{10})\). The bases are multiplicatively independent by the trace-conjugation argument from the preceding step. [Bugeaud–Laurent, Theorem 3](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf)

Set \(\mathcal D=8/f\), \(\ell=\log p\), \(A=\max(2,\ell/\mathcal D)\), \(B=\max(3,\ell/\mathcal D)\), and \(b'=E/(\mathcal D B)+1/(\mathcal D A)\). The height choices are valid since \(h(\epsilon)<\tfrac12\log38<2\) and \(h(\alpha)<\tfrac12\log350<3\). The resulting bound is
\[
v_p(W_0)\le U_p=
\frac{24pd}{(p-1)\ell^4}\mathcal D^4 AB
\max\!\left\{\log b'+\log\ell+0.4,\frac{10\ell}{\mathcal D},10\right\}^{2}.
\]
For every \(p\mid W_0\) with \(p\le10^{112}\), this gives \(j_p<10^{15}d-r_p\). The uniform comparison uses only \(E+1<10^{169}\), \(1<\ell<336\), \(A,B<84\), and a maximum below \(850\).

**Why this application cannot close the order argument.** The term \(10\ell/\mathcal D\) and the required height floors force \(U_p\ge2400pd/(p-1)\ge2400d\), even before using the large literal exponent. Subtracting the exact base depth cannot repair that. The norm identity for \(\epsilon^d-1\) gives \(2r_p\log p<d\log\epsilon<4d\), hence \(U_p-r_p>2398d\). This is a limitation of the stated application, not a claim about every possible \(p\)-adic linear-forms bound.

### Exact precision needed

Let \(T=10^{112}\). For a supplied divisor \(p\) with \(d\le T\), let \(k\) be the largest nonnegative integer satisfying \(dp^k\le T\). The full prime-power order exceeds \(T\) **exactly when**
\[
j_p\ge k+1.
\]
The earlier literal certificate gives \(d\ge4225\) and \(p\ge4224\). Since \(4225\cdot4224^{30}>T\), one always has \(k\le29\). Equivalently, for a supplied divisor it suffices to test whether the two principal units \(\epsilon^{dE}\) and \(\alpha^d\) agree modulo \(p^{r_p+k+1}\). This precision statement neither identifies a divisor nor requires a prime scan.

Conditionally, if that agreement is excluded for **every** divisor \(p\le P\) of \(W_0\), for some \(P\le T-1\), the high-order theorem forces a prime divisor greater than \(P\). The two-logarithm bound above does not supply that exclusion, and neither bound decides Gaussian splitting or odd inert valuation.

The finite comparisons are reproducible with integer arithmetic:


Run `python -I -S check.py` for the integer precision comparisons and literal control. These digits beyond the initial depth describe the exact test for a supplied divisor only. The cited general bound cannot provide the exclusion uniformly enough here.
