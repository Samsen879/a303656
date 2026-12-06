Two known H91 rows give an exact lift obstruction. At \(p=10079\) and \(q=161263\), all four combinations of reciprocal base phases are compatible. The first \(p\)-adic lift forces \(v_p(W)=1\) in every combination, even when \(q\) is repaired to **exact valuation two**. Thus one physical prime still excludes a Gaussian norm on an explicit infinite progression after the other row has been repaired.

### Reciprocal phases synchronize on the full gcd

On a chart \(t=b+Bj\), write \(n_0=E+Sb\) and \(s=SB\). For row \(i\), let \(w_i\) be the order of \(\gamma^2\) at the level of the read, and let \(m_i=w_i/\gcd(w_i,s)\) be its period in \(j\). If an oriented value and its inverse are both reachable at residues \(a_i,a_i'\), their reflection center \(\kappa_i=a_i+a_i'\) satisfies
\[
w_i\mid 2n_0+s\kappa_i.
\]
Subtracting for two rows gives \(\kappa_1\equiv\kappa_2\bmod g\), where \(g=\gcd(m_1,m_2)\). This uses \(\gcd(w_1,w_2)/\gcd(s,w_1,w_2)=g\), so it works at composite and even \(g\) without dividing by two.

Write the two projected pairs as \(\{a,\kappa-a\}\) and \(\{b,\kappa-b\}\) modulo the **whole** \(g\). Direct pairing requires \(g\mid a-b\); crossed pairing requires \(g\mid a+b-\kappa\). A row’s orientation stabilizes on the overlap exactly when \(2a\equiv\kappa\bmod g\). If exactly one row stabilizes, the projected sets cannot intersect. If both stabilize and intersect, all four sign pairs pass. Otherwise a nonempty intersection gives either the two direct pairs or the two crossed pairs. CRT extends each accepted pair to an infinite integer progression. These are whole-modulus tests; choosing a fresh sign at each factor of \(g\) can give a false accept.

The lift dependence is triangular. For physical primes \(p<q\), write the lifted periods after anchoring as \(d_p p^a,d_q q^b\), where \(d_i\) is the base period. Their gcd is
\[
\gcd(d_p,d_q)\,p^{\min(a,\nu_p(d_q))}.
\]
The larger row can read a prefix of the smaller row’s lift digits; its own \(q\)-adic lift remains private. At a simple Hensel zero, the first fixed digit differing from the zero determines the smaller valuation. If the fixed prefix agrees with the zero, deeper digits can be chosen independently. This is where compatible base phases can become incompatible lifted reads.

### Frozen control

Keep the ladder \(t\equiv43494\pmod L\), \(L=811\cdot1621\). The two reciprocal phase pairs are \(3043,3975\bmod5039\) for \(p\) and \(3013,5656\bmod10079\) for \(q\). At the first lift the exact matrix of \(W/p\bmod p\) is:

| \(p\) phase | \(q\) phase \(3013\) | \(q\) phase \(5656\) |
|---|---:|---:|
| \(3043\) | 2760 | 9473 |
| \(3975\) | 9473 | 2760 |

Thus the leading digit \(2760\) forces matched signs and \(9473\) forces crossed signs. Leading digit \(1\) is attainable on either \(p\) orientation separately, but is impossible jointly with a \(q\) hit. At the base level both signs stabilize modulo \(L\). The lifted gcd is the composite \(Lp\), whose \(L\) part is already fixed by the ladder and whose \(p\) part distinguishes the signs.

Both \(q\) phases admit an exact valuation-two repair. In particular,
\[
t\equiv1313426764122900551627086
\pmod{1736341487280386939320759}
\]
retains the ladder and gives \(v_q(W)=2,\ v_p(W)=1\) throughout. On the same \(q\) branch with the same full \(q^3\) read, taking the \(p\)-unit phase \(t\equiv0\bmod5039\) removes the \(p\) obstruction.


### Independent replay

`python3 -B verify.py` reconstructs the real base branches, all four first lifts, the explicit progression with exact odd valuation at p and exact even valuation at q, and a separate p-unit comparison. The p-adic obstruction is to norms on that progression, not to the whole frozen chart. The reciprocal alignment uses the whole gcd (which may be even or composite), with orientation maintained through all reads.
