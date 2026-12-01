# Classify signed quintic integral reductions of the literal septic at 7

**Exactly 70 degree-five integral reductions at \(7\) admit an ordinate and the signed component tests.** Every one has a **simple** \(X-2\) factor, and every one can be realized using a rational \(7\)-adic root of depth \(2\) at that factor. For an actual lift that passes, the root can have depth \(2\) or \(8\) only. Those two depths give opposite common signs in the odd-degree sextic components.

The replay constructs two irreducible rational septics with the same reduction and coefficient denominator that pass the signed tests at both \(7\) and \(11\), one at each depth. A third has the same reduction, denominator, and local ordinates, but fails the signed word at \(7\). **The original \(T\) and \(C\) remain UNKNOWN.**

### Exact classification at \(7\)

Strip the negative slopes, which contribute principal units to the branch ratios, and let \(B\) be the integral quintic. The forced negative sign at the rational \(G\)-root near \(t\) requires \(X-2\mid\bar B\). Write
\[
\bar B=(X-2)^m U,\qquad U(2)\ne0.
\]
For a simple residual branch factor \(f\) away from \(2\), use the corrected sign
\[
c_f=\chi_f\!\left((-1)^{m_f}
 \frac{\bar B/f^{m_f}}{(\bar H/f)^{m_f}}\right),
\qquad m_f=v_f(\bar B).
\]
The three even-degree bits \(c_q,c_{g_2},c_{g_{20}}\) must be positive. The odd \(G\)-factors away from \(2\) have degrees one and three. Their numerator signs must agree, since both ratios must be negative with the same denominator sign. If they agree, the required normalized sign of \(B(t)\) is \(\epsilon=-c_{g_1}\).

| \(m\) | After ordinate screen away from \(2\) | After \(q\) | After \(g_2\) | After \(g_{20}\) | After odd \(G\)-sign agreement |
|---:|---:|---:|---:|---:|---:|
| 1 | 627 | 301 | 156 | 70 | 70 |
| 2 | 96 | 41 | 17 | 12 | 0 |
| 3 | 17 | 6 | 3 | 0 | 0 |
| 4 | 3 | 0 | 0 | 0 | 0 |
| 5 | 1 | 0 | 0 | 0 | 0 |

The ordinate screen permits an odd residual multiplicity only if \(\bar H\) is square or zero in that factor’s residue field. Among the 70 survivors, \(U\) is squarefree. Its factor degrees are \(4\) in 45 cases, \(3+1\) in 17, \(2+1+1\) in 6, and \(2+2\) in 2.

**All 70 are locally feasible.** Lift the root at \(2\) to \(\alpha=t+49u\), choosing \(u=3\) or \(4\). Both give a square ordinate, a negative ratio at the rational \(G\)-root near \(t\), and principal-unit ratios at the two small sextic components. The normalized denominator sign is
\[
\chi_7\!\left(B(t)/49\right)=\chi_7(-u\,U(2)).
\]
The two choices of \(u\) give opposite signs, so one realizes the required \(\epsilon\). An ordinary factor of \(U\) lifts with a square-unit ordinate. A factor meeting a simple branch away from \(2\) can be lifted in its unramified field by Hensel solving \(H(X)=49\) near that branch. This gives a separable local support for every surviving reduction. The character formulas used in the enumeration apply to these lifts, including the branch corrections.

### What the exact depth changes

For an actual ordinate lift of one of these reductions, put \(n=v_7(\alpha-t)\) and \(u=(\alpha-t)/7^n\). The ordinate rules exclude \(n=1\), depths \(3\) through \(7\), and odd \(n\ge9\). At even \(n>8\), the ordinate forces \(\chi_7(u)=-1\), because its normalized leading unit is \(-8u\). The \(G\)-ratio at the root near \(t\) then has positive sign \(\chi_7(-u)\), so it fails. The remaining exact tests, **assuming the ordinate exists**, are:

| Depth | Extra test at the root near \(t\) | Common sign at the two odd sextic components |
|---:|---|---|
| \(2\) | \(\chi_7(-u\,U(2))=\epsilon\) | \(+\) |
| \(8\) | \(\chi_7(u)=+1\) and \(\chi_7(-u\,U(2))=\epsilon\) | \(-\) |

At depth \(2\), the ordinate already forces the \(G\)-ratio to be negative: after dividing \(H(\alpha)\) by \(d^6(\alpha-\gamma_0)/d\), where \(d=\alpha-t\), the residual unit is the nonsquare \(-25\). At depth \(8\), the \(G\)-ratio sign is \(\chi_7(-u)\). The depth-\(8/3\) sextic root has square class \(+1\) in its cubic field, since its cube divided by \(7^8\) has residue \(-2/5=1\). Its ratio therefore also has sign \(\chi_7(-u)\). At the rational depth-eight sextic root, the quotient of \(J(d)\) by the tied linear factor has valuation \(8\) and unit residue \(2\). The ordinate forces the ratio at that root to have negative sign. This proves the paired sextic signs in the table.


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. Exact exhaustion yields 70 integral quintic reductions, all simple at X-2 and locally feasible at depth 2. Actual signed-passing lifts have depth 2 or 8, with opposite odd sextic signs. Three same-denominator rational controls replay; no global T/C solution.
