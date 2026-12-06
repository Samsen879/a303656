The full ordinate condition gives a quantitative restriction on rational parameters in the original degree-seven chart. For reduced \(k=a/b\) with \(b>0\), put \(\operatorname{ht}(k)=\max(|a|,b)\). The number of \(k\) of height at most \(B\) for which
\[
H(X)=(t-X)G(X)J(X-t)
\]
is a square in \(\mathbb Q[X]/(X^7-k)\) is
\[
\boxed{O\!\left(B^{55/194}\right)}.
\]
The count includes all possible realizations of the designated \(T\) in this chart, since it imposes the ordinate condition before the Kummer condition. It supplies no height cutoff or rational divisor. **The original \(T\) and \(C\) remain UNKNOWN.**

### Good-prime counts

Write \(P(k)=N_{\mathbb Q[X]/(X^7-k)}H(X)\), the same squarefree degree-34 polynomial from the preceding replay. Use primes away from \(2\cdot7\), the leading coefficient of \(P\), \(P(0)\), and \(\operatorname{disc}(P)\). For the projective reduction of a rational \(k\), allow \(0,\infty\) and all zeros of \(P\) without a test. This adds at most 36 classes. At any remaining residue the algebra is unramified and \(H\) is a unit in every component. A rational ordinate requires its reduction to be a square in every component.

The allowed class count is \(\nu_c p+O(\sqrt p)\), uniformly for \(p\equiv c\pmod7\).

| \(c\) | \(\nu_c\) |
|---|---:|
| \(1\) | \(55/128\) |
| \(2,4\) | \(1/8\) |
| \(3,5\) | \(1/4\) |
| \(6\) | \(1/16\) |

For \(c\ne1\), write \(k=x^7\) uniquely in \(\mathbb F_p^\times\). If \(f=\operatorname{ord}_7(p)\), the Frobenius orbits \(O\) on \(\mu_7\) consist of \(\{1\}\) and \(6/f\) orbits of length \(f\). The square test on the component for \(O\) is the base-field character test on
\[
Q_O(x)=\prod_{\zeta\in O}H(\zeta x).
\]
The product over all the orbits is \(P(x^7)\), which is squarefree at these primes. Thus every nonempty product of the \(Q_O\) is squarefree and nonconstant. Expanding the simultaneous square indicators and applying the quadratic character-sum bound to each nonempty product gives the leading proportion \(2^{-(1+6/f)}\). The same argument on seventh-power classes for \(c=1\) gives proportion \(1/128\) within that subgroup. [Weil, *On Some Exponential Sums*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

If \(c=1\) and \(k\) is a non-seventh power, \(X^7-k\) is irreducible. Frobenius multiplies a root by a nontrivial seventh root of unity and has orbit length seven. Its square test is exactly \(\chi_p(P(k))=1\). The complete character sums of \(P(k)\) and \(P(x^7)\) are both \(O(\sqrt p)\), so the sum restricted to non-seventh powers is also \(O(\sqrt p)\), by subtraction. The combined proportion is \((6/7)(1/2)+(1/7)(1/128)=55/128\).

### Height bound and the finite-panel distinction

Let \(n\) rational parameters of height at most \(B\) survive, and let \(u_p\) be the number of allowed projective classes at \(p\). For each pair of distinct parameters, the nonzero determinant \(a_ib_j-a_jb_i\) has absolute value at most \(2B^2\). At \(p\), Cauchy–Schwarz gives at least \(n^2/u_p-n\) ordered distinct pairs whose determinant is divisible by \(p\). Summing yields the finite inequality
\[
n\bigl(S(Q)-L\bigr)\le \Theta(Q)-L,\qquad
S(Q)=\sum_{p\le Q}\frac{\log p}{u_p},\quad
\Theta(Q)=\sum_{p\le Q}\log p,\quad L=\log(2B^2),
\]
where the sums use the selected good primes. This is the projective determinant version of the larger sieve. [Gallagher, *A Larger Sieve*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/18/0/97714/a-larger-sieve)

Using all good primes, the weighted Mertens estimate in the six classes modulo 7 gives
\[
S(Q)=\frac{40+128/55}{6}\log Q+O(1)
     =\frac{388}{55}\log Q+O(1).
\]
The contribution from the \(O(\sqrt p)\) class-count errors converges. Taking \(Q=c_0 B^{55/194}\) with a sufficiently large fixed \(c_0\) makes \(S(Q)-L\ge1\), and \(\Theta(Q)=O(Q)\) gives the claim. [Weighted Mertens estimates in arithmetic progressions](https://link.springer.com/article/10.1007/s40993-025-00640-y)

In contrast, **any finite collection of nonempty open local disks** admits infinitely many rational parameters by CRT. This remains true if \(X^7-k\) must be irreducible over \(\mathbb Q\): impose \(v_\ell(k)=1\) at a fresh prime \(\ell\) to make the polynomial Eisenstein there. The height bound uses a growing set of primes and constrains rational ordinate realizability. It neither multiplies fixed-prime densities nor assigns any of those CRT parameters a global ordinate.

### Exact native controls

Append this block to the preceding full standard-library replay, which defines `G`, `JX`, `P`, `t`, `ev`, and `der`. It checks all four Frobenius cases at fixed good primes. At \(37\), for example, \(k=12\) passes the scalar norm test and fails the full ordinate test, while \(k=13\) passes both locally.

Run `python3 -B ordinate_larger_sieve.py`. Root verified four good-prime controls at 29,23,41,19; the extra illustrative local-only p=37 test is not a good sieve prime because P(0)=0 modulo 37, and is not used in the asymptotic. Independent proof audit pending. Height count is for the specified chart alone.
