# Classify exactly which rank-seven seeds lift modulo C²

A seed-to-witness contract for #925, not a construction of the seed or a decision on literal C. Tested genuine positives and negatives.

**A single extended-gcd step lifts a correctly prepared seed modulo \(C\) to the #925 certificate modulo \(C^2\).** It works at even inert factors without a square root of \(-1\bmod C\). The limitation is exact: a successful seed either already yields that square root or already exposes a proper factor of \(C\). I did not obtain either from the literal input. **\(C\) remains UNKNOWN.**

### The seed-to-certificate contract

Let \(n>1\) be odd, with \(\gcd(n,A)=1\) and a supplied root \(\rho^2\equiv-A\bmod n\). Given a seed \((x,z)\) with \(x^2-Az^2\equiv0\bmod n\), put
\[
g=\gcd(n,x,z),\qquad h=\frac{x^2-Az^2+n}{n}.
\]
There is a lift \((X,Z)\equiv(x,z)\bmod n\) satisfying \(X^2-AZ^2\equiv-n\bmod n^2\) **exactly when \(g\mid h\)**. Writing \(X=x+nu,\ Z=z+nv\) reduces the lift to
\[
2xu-2Azv\equiv-h\pmod n.
\]
The gcd of the two coefficients and \(n\) is \(g\), so extended Euclid both decides the condition and constructs the lift.

This locates the arithmetic work before the lift:

- **\(g=1\).** The seed equation forces both \(x\) and \(z\) to be units at every prime dividing \(n\). The seed already gives \((\rho z/x)^2\equiv-1\bmod n\).
- **\(1<g<n\).** The seed itself gives a proper divisor. It lifts only if the additional test \(g\mid h\) passes.
- **\(g=n\).** Both coordinates vanish modulo \(n\), so \(h\equiv1\bmod n\) and there is no lift.

At an inert \(p^e\parallel n\), \((A/p)=-1\) implies that the valuation of \(x^2-Az^2\) is twice the smaller coordinate valuation. A liftable seed therefore needs \(e\) even, both coordinates at depth at least \(e/2\), and the scaled norm to equal \(-n/p^e\bmod p^{e/2}\). This is the singular seed condition that ordinary unit-derivative lifting bypasses. Failure of a particular seed is not evidence of odd valuation.

### Exact controls and literal stop

For the true positive \(49\), take \(A=13,\rho=6\). The seed \((14,21)\) has \(g=7,\ h=-112\) and lifts to \((1484,2373)\bmod49^2\). The different seed \((7,0)\) has the same \(g\) but fails with \(h=2\). Thus the construction really can lift at an even inert factor, and a failed seed on that same integer proves nothing about its norm status.

For the true negative \(2093=7\cdot23\cdot13\), the ternary witness \((2,8,45)\) gives \(A=17\) and \(\rho=-34/45\bmod2093\). The nonzero seed \((322,161)\) gives \(g=161,\ h=-160\), so it cannot lift. The negative status follows independently from \(v_7(2093)=1\).

At literal \(C\), the zero seed fails, and \((\rho,1)\) is not a zero seed: its norm is \(-2A\bmod C\), a unit. The remaining contract is to provide a nontrivial seed satisfying the divisibility test. The lift itself cannot replace that input with factor information.

