A single known prime gives an exact same-orientation obstruction on an infinite frozen chart. At \(p=66587\), the chart retains period \(13\). Its \(13\)-primary test forces one orientation, its \(197\)-primary test forces the inverse, and the dyadic test allows both. Thus each separate test passes on the same reciprocal branch, yet **no integer on the chart hits the row**. A neighboring chart makes the orientations agree and gives an infinite family with exact valuation one at \(66587\).

### Combined primary certificate

Let the norm-one group at \(r\) have order \(N=r-\chi\). On a chart let the target be \(CG^j\), with \(d=\operatorname{ord}(G)\). For each maximal primary divisor \(q\) of \(N/d\), put \(M_q=N/q\). A reciprocal pair \(\alpha,\alpha^{-1}\) meets the chart exactly when **one sign** \(\epsilon\) satisfies
\[
\alpha^{\epsilon M_q}=C^{M_q}\qquad\text{for every }q.
\]
The sufficiency follows from \(\gcd_q M_q=d\), so the selected root divided by \(C\) lies in \(\langle G\rangle\).

There is a trace-only test for the shared sign. Put \(\operatorname{tr}(x)=(x+x^{-1})/2\). After the separate trace tests pass, a component with \(C^{M_q}\) self-inverse permits both signs. Each other component forces one. For two forcing components, equality at the **summed exponent** \(M_q+M_{q'}\) tests agreement. Indeed, with \(U=C^{M_q}\) and \(V=C^{M_{q'}}\),
\[
\operatorname{tr}(UV)-\operatorname{tr}(U/V)
=\tfrac12(U-U^{-1})(V-V^{-1})\ne0.
\]
Comparing each forcing component to one reference suffices. On the original odd anchor, the dyadic target is one, so that component removes pairs but leaves both orientations of any surviving pair.

### Exact frozen charts

Use \(B=(811\cdot1621)(10079\cdot161263)\) and \(t=b_1+Bj\), where
\[
b_1=164173111501573816375449.
\]
I chose this auxiliary origin to preserve the earlier \(66587^2\) and ladder readings while making \(W\equiv55800\pmod{161263}\) throughout. The original \(E,S\) and all frozen gates are unchanged.

At \(p=66587\), the two roots in the split Pell torus are \(1753,34528\), reciprocal to each other. The other trace has nonsquare discriminant. On \(j=j_0+197u\) the period is \(13\), and the primary readings are:

| Root or chart target | \(2\) | \(13\) | \(197\) |
|---|---:|---:|---:|
| \(\alpha=1753\) | 1 | 34406 | 22588 |
| \(\alpha^{-1}=34528\) | 1 | 50247 | 3847 |
| \(j_0=134\) | 1 | 34406 | 3847 |
| \(j_0=127\) | 1 | 34406 | 22588 |

For \(j_0=134\), the summed-exponent trace defect is \(17626\bmod66587\). Hence \(W\) is a unit at \(66587\) on the whole chart.

For \(j_0=127\), the matching phase is \(j=1900\bmod2561\). Writing \(j=1900+2561k\), the ordinary first lift gives
\[
W/p\equiv54292+19477k\pmod p.
\]
Every \(k\not\equiv66509\pmod p\) has valuation exactly one, so this single prime excludes a Gaussian norm on each of those infinite progressions. At \(k=66509\), the valuation is exactly two, with \(W\equiv13712p^2\bmod p^3\).


### Independent replay and exact scope

Run `python3 -B verify.py` to replay the literal chart inputs, distinguish the primary signs and check the first-lift coefficients and exceptional even point. The arithmetic progression identity follows from γ to the increment being 1 modulo p, so raising it to k is affine modulo p². This shows exactly one residue class per **fixed matching orientation** at the row period; a reciprocal pair can yield two classes if both orientations pass. If N/d=1 the primary tests are empty and the group is the full torus. The incompatible chart rules out this row, not a whole Gaussian norm; the odd-valuation progressions of the separate chart give a local obstruction. No tenth integer follows.
