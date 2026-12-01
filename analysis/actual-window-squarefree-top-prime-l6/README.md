The squarefree top-prime contribution with cofactor dividing \(1512=216\cdot7\) has \(L^6\) norm **less than \(0.01\sqrt{\bar\Phi_Q}\)** at the \(s=98\) gate. The bound includes all eligible primes through \(2^{94}\) and keeps the terms linear in a single prefix error. At the actual phase \(179\bmod1512\), a mod-\(13\) control shows that separating the shared exponent clocks reverses the sign of one discrepancy.

### Squarefree top-prime estimate

Keep the literal prefix lengths \(L_a=1+\lfloor\log(X/4)/\log a\rfloor\), \(a=3,5\), and the original two-square profiles \(J,H\) on the reference residue grid modulo \(Q\). Write \(C=\log X\), \(Z=2^{94}\), and \(m=1512\). With \(P_d\) denoting target projection modulo \(d\), put
\[
F_p=(P_{mp}-P_m)(J-H),\qquad
F=\sum_{\substack{p\le Z\\p\nmid15m}}F_p .
\]
The sum uses primes \(p\). Each difference selects exactly the conductors \(dp\), \(d\mid m\), so this is a whole conductor family. It is disjoint from the previous prime-power lift family.

For odd \(p\), the normalized two-square kernel is
\[
\nu_p(y)=1+\chi_p(-1)\bigl({\bf1}_{y=0}-1/p\bigr).
\]
Thus \(F_p\) is the literal difference of two label-pair histograms against the centered point mass on the \(p\)-coordinate, with the same weight \(\nu_m(n_m-x_m-y_m)\) in both histograms. Conditional on the target residue \(n_m\), all \(F_p\) are centered and independent under uniform target measure. Their label distributions still use the shared orbit clocks.

Here are bounds uniform in \(n_m\). Let \(k_a(p)=\operatorname{ord}_p(a)\), and let \(U=2^{31}\). Then
\[
\|F_p\|_\infty\le\frac{270}{C},\qquad
\|F_p(n_m,\cdot)\|_{2,p}
 \le \frac{22000}{C\sqrt U}+\frac{65000\sqrt p}{C^2}
 \quad\text{if }\min(k_3(p),k_5(p))>U.
\]

To prove them, the eventual clocks modulo \(m\) have lengths \(K_3=6,\ K_5=18\) and transients \(e_3=3,\ e_5=0\). In clock class \(i\), the \(p\)-orbit is a coset of \(\langle a^{K_a}\rangle\), of length \(k'_a=k_a(p)/\gcd(K_a,k_a(p))\). Split the signed prefix error into the incomplete orbit in each class, the discrepancy of its class mass, and the transient. The incomplete orbit uses the exact number of prefix terms in that class.

At each nonzero additive frequency, completing the incomplete orbit on its cyclic exponent group gives
\[
\sum_i|\widehat\delta_{a,i}|
 \le \sqrt p\,\frac{K_a(3+\log p)+2e_a}{L_a}.
\]
Here transient atoms may be treated as separate classes. For the completion, the nonzero Fourier coefficients of the centered interval have absolute sum at most \(2+\log p\), by the geometric-series bound \(1/(2\min(h,k'_a-h))\). Each twisted coset sum is at most \(\sqrt p\), by expanding the coset character into multiplicative characters modulo \(p\) and evaluating the complete Gauss sums. The class-mass and transient terms have total absolute mass at most \((K_a+2e_a)/L_a\). For base \(5\), the sum of the unnormalized \(\ell^2\) norms of the same class errors is at most \(3K_5\sqrt p/(2L_5)\), using the exact incomplete-orbit bound \(\sqrt{k'_5}/(2L_5)\) in each class.

Expand the histogram difference into its two linear terms and one quadratic term. A complete \(p\)-orbit has unnormalized \(\ell^2\) norm \(1/\sqrt{k'_a}\). Parseval on the centered \(p\)-coordinate bounds each linear term by the displayed Fourier estimate divided by \(\sqrt p\), times the opposite complete-orbit norm. The quadratic term uses the base-\(5\) class error norm in place of that orbit norm. Multiplying by \(\|\nu_m\|_\infty=64/21\), using \(L_3\ge9C/10,\ L_5\ge3C/5\) and \(\log p<66\), yields the stated \(L^2\) bound. For the uniform bound, a given \(p\)-address occurs at most \(K_a\) times in a whole joint orbit. The signed prefix error over that address has total absolute mass at most \((K_a+2e_a)/L_a\), including the transient. Apply this to the two terms \(\delta_3*\mu_{X,5}+P_3*\delta_5\), then allow a factor of two for centering.

At most \(4U^2\) primes have either order at most \(U\), by counting distinct prime divisors of \(\prod_{j\le U}(3^j-1)(5^j-1)\). Thus with \(b=270/C\), a uniform bound on the conditional variance sum is
\[
V=4U^2 b^2
  +2Z\left(\frac{22000^2}{C^2U}+\frac{65000^2Z}{C^4}\right).
\]
The centered sixth-moment expansion gives \(\mathbb E|F|^6\le15V^3+25b^2V^2+b^4V\). The terms come from multiplicities \(2+2+2,\ 4+2,\ 3+3,\ 6\). At \(C_0=(2/3)2^{98}\), the rational comparison below gives the claimed strict bound, which holds for every real \(X\ge2^{2^{98}}\) by monotonicity. The physical transfer retains the original \(X<n\le2X\) endpoints and their error allowance. See #2057 for physical definitions and #2113 for gate replay.

### Exact shared-clock control

At \(X=10^6\), the literal lengths are \(12,8\). Take \(p=13\) and \(n_m=179\). The genuine \(F_{13}\) has mean zero across the \(13\) target addresses and takes both signs. At \(n_p=2\) it equals \(-545/9828\). Replacing each complete joint orbit by the product of its two marginal orbits changes the value at that address to \(1537/29484>0\).

Run `python3 verify.py` for exact constants and the native shared-clock control.

With the prior prime-power bound included, the two controlled families together cost less than \(0.01001\sqrt{\bar\Phi_Q}\) in \(L^6\). A sufficient next input is a one-sided sixth-norm bound of \(0.98999\sqrt{\bar\Phi_Q}\) for the remaining discrepancy, or a direct estimate on that residual at the true active hinge. In particular, the argument does not bound interactions with multiple top primes outside \(1512\). The \(s=98\) onset remains uncertified.
