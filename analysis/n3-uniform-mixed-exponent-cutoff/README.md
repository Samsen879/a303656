**The Gaussian reduction gives an effective exponent cutoff for every mixed assignment, uniformly over the unknown donors.** If 37 or 41 is alone on one side of \(W\pm U\), every exponent is below \(10^{64}\). The largest cutoff over all mixed assignments is \(10^{78}\). These are actual exponent bounds, distinct from the earlier \(S\)-unit cardinality bound. They are still far too large for exhaustive search. **Literal \(C\) remains UNKNOWN.**

### A two-variable equation with fixed prime support

Write \(Z=U+iV\), \(T=W+iV\), \(X=W-U=d k_X\), and \(Y=W+U=e k_Y\). Choose Gaussian divisors \(\gamma_X,\gamma_Y\) of \(Z\), of norms \(k_X,k_Y\), respectively. The congruences \(W\equiv U\) on the \(X\) side and \(W\equiv-U\) on the \(Y\) side give
\[
Z=\gamma_X\gamma_Y\eta,\qquad
T=\gamma_X\bar\gamma_Y\lambda,\qquad
N(\eta)=n,\quad N(\lambda)=L.
\]
Using \(T-Z=d k_X\) and cancelling \(\gamma_X\) gives
\[
\frac{\eta}{\lambda}\frac{\gamma_Y}{\bar\gamma_Y}
+\frac d\lambda\frac{\bar\gamma_X}{\bar\gamma_Y}=1.
\]

The two variables are \(S\)-units supported on **one Gaussian prime above each base assigned to \(X\)** and **both primes above each base assigned to \(Y\)**. Neither norm’s unknown factors enter this set. The donors enter only as coefficients, with exact heights
\[
h(\eta/\lambda)=h(d/\lambda)=\tfrac12\log L.
\]
Indeed, \(\gcd(n,L)=\gcd(d,L)=1\), \(n<L\), and \(d^2\le r^2<L\). The finite denominator contribution is therefore exactly \(\tfrac12\log L\), and the archimedean contribution is zero.

I did not obtain a certified factorization of \(L\) or a complete donor list. The uniform coefficient height removes the need for either in proving the cutoff.

### Literal cutoffs

I used Győry’s explicit two-variable \(S\)-unit bound. Over \(\mathbb Q(i)\), the class number is one, the unit rank is zero, and the \(S\)-regulator is the product of the logarithms of the finite-place norms. The theorem uses the **third-largest prime-ideal norm, counted with multiplicity**, so the choice of which side to call \(Y\) matters. [Győry, Theorem 1 and §4](https://arxiv.org/pdf/1901.11289)

| Mixed assignment, up to exchange of sides | Upper cutoff for each exponent |
|---|---:|
| 37 or 41 alone | \(10^{64}\) |
| \(67362697\) alone | \(10^{70}\) |
| \(P\) alone | \(10^{71}\) |
| Two against two, \(67362697\) and \(P\) together | \(10^{73}\) |
| Two against two, \(67362697\) and \(P\) separated | \(10^{78}\) |

For example, when \(Y\) contains only 37, there are five finite places and the third-largest norm is 41. Using \(H_{\rm coeff}<309\), \(R_S<261250\), and the prime-norm factor bounded by 46 gives
\[
h\!\left(\frac{\bar\gamma_X}{\bar\gamma_Y}\right)
 < 6^5\,48^{27}\,2^{17}\cdot46\cdot261250\cdot309.
\]
The variable on the left has height exactly \(\tfrac12\log\max(k_X,k_Y)\), because its numerator and denominator are coprime Gaussian integers. Each exponent is at most twice that height divided by the logarithm of its base. Since every base has logarithm greater than 3, the displayed cutoff follows.

This makes each mixed family effectively finite. In principle, the Gaussian residue test can check that finite region without enumerating donors or factoring \(C\). I have not run that exhaustive search.



Run `python3 verify.py`. Győry's Theorem 1 (2.4) and regulator normalization are applied with normalized degree 2, unit rank 0, and one complex place. The max-height factor uses log(2)<0.7 and log log P<5; for third norm 41 use log 41>3 and for 67362697 use log 67362697>16. The finite exponent box is genuinely effective but infeasible to enumerate. Literal C and the full mixed-support decision remain open.
