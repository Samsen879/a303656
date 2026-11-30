# An exact rounded triple cut and a dyadic mask disjunction

**At \(H=868\), one rounded triple cut and a split on the dyadic mask of \(1\bmod4\) give the integer lower bound \(452{,}551{,}381\).** This more than doubles the previous \(213\) million bound. The remaining ratio to the known optimum \(22{,}191{,}345{,}792\) is between 49 and 50.

### The cut and the two branches

Take \(T=\{4,8,368\}\). Charge a row with rejection mask \(A\) the integer rank
\[
r(A)=\left\lceil |A\cap T|/2\right\rceil.
\]
A complete certificate has total rank at least 2. Its rows collectively hit at least three points of \(T\), so their ranks sum to at least \(3/2\), and the sum is an integer. The explicit half-weight cover has rank exactly **\(3/2\)** and fails this cut.

Now split on whether the dyadic row has **exactly the rejection mask** of \(1\bmod4\).

- **Mask present.** The dyadic row costs at least 4. If the ternary row is omitted or has depth below four, one of \(\{4,8,152,248\}\) and \(\{4,28,52,244\}\) survives both heads. No allowed reserve prime divides a pair difference in either quadruple. Such a quadruple needs four reserves. Consequently the ternary row costs at least 81, and the branch costs at least \(4\cdot81(7\cdot11\cdot19)^2=693{,}479{,}556\).
- **Mask absent.** The exact optimum of the fractional relaxation with the triple cut and the three-reserve count cut is
  \[
  L=\bigl(2^{3922}3^{1200}(7\cdot11\cdot19)^{1508}\bigr)^{1/754},
  \qquad 452{,}551{,}380<L<452{,}551{,}381.
  \]
  A rational product dual gives the lower bound, and a fractional cover of denominator 754 attains it. The replay also checks that \(L\) exceeds twice the previous count-cut optimum.

For the absent branch, the row inequalities are
\[
\left(\prod_{h\in A}W_h\right)G^{[p\ge7]}J^{r(A)}
   \le C_p(p^e)^{1131}.
\]
There are exactly three useful reserves, and the rank sum is at least two. Multiplying the inequalities for the selected rows gives
\[
M^{1131}\ge \frac{\prod_h W_h\,G^3J^2}{\prod_p C_p}.
\]
The same bound holds for the strengthened fractional relaxation. All weights, credits and multipliers below are exact rationals.

### Standalone replay

The checker verifies the three-reserve count cut on the 17 inclusion-minimal residuals of an 18-shift projection. It uses occupied-prefix menus at all depths, then checks only the two quadruples in the present branch and the row inequalities in the absent branch. The known integer witness is included as a positive control.

For completeness, the menu cutoff at 2 is \(L_2+4\); at an odd prime it is the first even \(E\) with \(E-1>L_p\), where \(L_p\) is the maximum pair valuation among the shifts and endpoint. Above the cutoff, projection leaves at most one unresolved element \(z\). If that element needs rejection, \(z+3\cdot2^{E-2}\) at 2 or \(z+p^{E-1}\) at an odd prime restores it while preserving all other statuses. Outside the difference-factor primes the masks are singletons, so the tail inequality is checked at the first such prime, 199.

Run `python3 verify.py` for the compact exact two-branch lower certificate. This is a lower bound, not improved witness/modulus optimum.
