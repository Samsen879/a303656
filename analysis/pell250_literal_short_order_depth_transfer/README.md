**Three families of supplied orders are excluded for the literal \(W_0\), without factoring \(W_0\) or scanning primes.** If \(p\mid W_0\) and \(d=\operatorname{ord}_p(19+6\sqrt{10})\), none of the following can hold:
\[
dp\mid 9E\pm20,\qquad dp\mid17107E\pm28578,\qquad
dp\mid1521E\pm230.
\]
Here \(E=20(R+MK)\) is the unchanged literal exponent. The same method gives an exact valuation when two independently computed depths differ. In particular, it recovers the raw valuation two at the removed inert prime \(1319\) using a short exponent relation that avoids the equal-depth cancellation in the earlier test.

### Transfer at prime-power precision

Write \(\epsilon=19+6\sqrt{10}\), \(x=\epsilon^E\), \(g(S)=S^2+356S+3284\), and \(T_\pm=-178\pm20\sqrt{71}\). Let \(L_b(z+z^{-1})=z^b+z^{-b}\), \(U_a=\epsilon^a+\epsilon^{-a}\), and
\[
Q_{a,b}=(U_a-L_b(T_+))(U_a-L_b(T_-)).
\]

Suppose \(d\mid bE-a\) and put \(H=r_p+v_p((bE-a)/d)\), where \(r_p=v_p(\epsilon^d-1)\). Then \(\epsilon^{bE}\equiv\epsilon^a\bmod p^H\). If \(p^h\mid t+2\) for \(h\le H\), the actual trace \(S=x+x^{-1}\) satisfies \(g(S)\equiv0\bmod p^h\), and \(L_b(S)\equiv U_a\bmod p^h\). Reducing the two-factor norm modulo \(g\) therefore gives \(p^h\mid Q_{a,b}\). In particular,
\[
v_p(Q_{a,b})<H\quad\Longrightarrow\quad v_p(t+2)\le v_p(Q_{a,b}).
\]
The same statement uses \(bE+a\) for the opposite sign. This gives an effective obstruction for any supplied short relation with \(p^H>|Q_{a,b}|\), or whenever the exact modular valuation of \(Q_{a,b}\) is below \(H\).

There is an exact version. Assume \(p\mid t+2\), \(p\nmid b\), the two values \(L_b(T_\pm)\) are distinct modulo \(p\), and \(U_a\not\equiv\pm2\bmod p\). At the Hensel root \(\alpha\equiv x\bmod p\), only the factor for its trace orientation contributes to \(v_p(Q_{a,b})\). The identity
\[
(z+z^{-1})-(w+w^{-1})=(z-w)(1-(zw)^{-1})
\]
with \(z=\alpha^b,\ w=\epsilon^a\) has a unit second factor. Thus \(v_p(Q_{a,b})=v_p(\alpha^b-\epsilon^a)\). Raising \(x/\alpha\equiv1\bmod p\) to \(b\) preserves the valuation. Comparing the two differences against \(\epsilon^a\) proves
\[
v_p(t+2)=\min\{H,v_p(Q_{a,b})\}
\quad\text{if }H\ne v_p(Q_{a,b}).
\]
At equal depths, cancellation can increase the valuation, as the last control shows.

| Literal raw control \(p\) | \((a,b)\) | \(H\) | \(v_p(Q_{a,b})\) | \(v_p(t+2)\) |
|---:|---:|---:|---:|---:|
| 73 | \((20,9)\) | 3 | 2 | 2 |
| 1319 | \((28578,17107)\) | 3 | 2 | 2 |
| 4909 | \((230,1521)\) | 2 | 1 | 1 |
| 1319 | \((6,13)\) | 1 | 1 | 2 |

### Whole-family exclusion

For \(p\mid W_0\), a relation \(dp\mid bE\pm a\) forces \(p\mid\gcd(Q_{a,b},bE\pm a)\). The six exact gcds are:

| \((a,b)\) | Minus | Plus |
|---:|---:|---:|
| \((20,9)\) | \(20\cdot73^2\) | \(100\) |
| \((28578,17107)\) | \(2\cdot1319^2\) | \(2\) |
| \((230,1521)\) | \(10\cdot4909\) | \(250\) |

All prime support in the table is absent from \(W_0\). The gcds use only modular Lucas recurrences with moduli \(bE\pm a\), so the certificate requires neither the full eliminants nor the cofactor. The standalone `check.py` checks all six gcds, the four depth controls, and \(e=73\). The original 47-gate verifier also passed.

These exclusions apply to the displayed order families. They give no bound for orders lacking a suitable short relation and leave the two-square status of \(W_0\) unresolved.

Run `python -I -S check.py`. The exact exclusion is only for the three short-order families stated, and the comparison theorem requires the unit and distinct-root hypotheses. The remaining literal norm is unresolved.
