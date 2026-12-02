# Exclude odd and valuation-three denominators for the original signed support

**Every genuine septic support for the target has \(v_2(D)=2\) or \(v_2(D)\ge4\)**, where \(D\) is its least coefficient denominator. This excludes the preceding real/local all-even control, whose denominator is odd. At the remaining lowest depth, \(v_2(D)=2\), the literal sextic forces **negative square** as the global sextic sign. It also forces \(16\mid P(t)\).

Thus \(v_2(D)=2\) is incompatible with six nonintegral roots at \(47\), which force the positive sextic sign. On the integral-quintic branch at \(7\), it requires depth \(8\) at the root near \(t\), excluding depth \(2\). These are support restrictions. **The original \(T\) and \(C\) remain UNKNOWN.**

### The \(G\)-field excludes odd denominators

Write \(P=DS\) for the primitive integer numerator. The global identities give \(P(t)=s^2\) and \(-P(\gamma)=W(\gamma)^2\) in the literal \(G\)-field. Since \(\bar G\) at \(2\) is squarefree with factor degrees \(8,19\), the power basis is integral and the square root has \(2\)-integral coefficients.

For each binary polynomial \(\bar P\) of degree at most seven, its square root in \(\mathbb F_2[X]/\bar G\) is unique. The square modulo \(4\) is independent of the lift of that root modulo \(2\). Enumerating the 256 binary polynomials, imposing primitivity, degree at most seven, and \(P(t)\) square modulo \(4\), leaves exactly these forms:
\[
P\equiv X^7-1\pmod4
\quad\text{or}\quad
P\equiv-U^2\pmod4,
\quad
0\ne U\in\{0,1\}[X],\ \deg U\le3,\ U(1)\equiv0\pmod2.
\]
In all cases \(s\) is even. The second form has \(4\mid D\) and \(4\mid P'(t)\).

If \(D\) is odd, the first form is mandatory and \(D\equiv1\bmod4\). The monic support therefore reduces modulo \(4\) to \(X^7-1\). Its two cubic factors lift uniquely from their distinct irreducible reductions modulo \(2\). On each of those unramified cubic components, the replay evaluates the literal ordinate polynomial \(H=(t-X)G(X)J(X-t)\) modulo \(4\). In both cases the value differs from the square of its unique residual square root. Thus the ordinate cannot exist on either component. This eliminates the odd-denominator case and proves \(4\mid D\).

### Two rational places of the sextic at \(2\)

Let \(J_X=J(X-t)\). Its leading coefficient has valuation \(4\), and its coefficient of \(X^5\) is odd. The polynomial \(16^5J_X(U/16)\) has a simple unit root with \(U\equiv-1\bmod8\). It gives a rational sextic root \(\beta_\infty=U/16\).

If \(v_2(D)=3\), the leading term of \(P(\beta_\infty)\) uniquely dominates and has valuation \(-25\), impossible for either signed square. If \(v_2(D)=2\), then
\[
2^{26}P(\beta_\infty)\equiv -(D/4+4P_6)\pmod8.
\]
The odd part \(D/4\) is \(1\bmod4\), since the global denominator is a two-square norm. Therefore the only possible sextic sign is \(-1\), and \(D/4+4P_6\equiv1\bmod8\).

The other rational sextic root used here is \(\beta_0=t+d\), with \(d\equiv108\bmod128\), obtained from the simple even root of \(J(d)\). Since \(4\mid P'(t)\) and \(v_2(d)=2\), \(P(\beta_0)\equiv P(t)\bmod16\). If \(v_2(s)=1\), then \(P(\beta_0)/4\equiv1\bmod4\), so it cannot be a negative square. Hence the negative sextic sign requires \(4\mid s\), in particular when \(v_2(D)=2\).


### Replay

Run `python3 -B replay.py`. Exact mod-4 G-field census and literal sextic rational places force v2(D)=2 or v2(D)>=4; valuation 2 forces negative sextic sign and 16|P(t). Local controls check required components, not the full ordinate. No global solution.
