**The moving \(+2\) chart is impossible on two entire protected classes, \(k\equiv52,161\pmod{659}\).** At the literal index \(k=52\), this also rules out the raw integer norm. At \(k=660370\), the raw norm is locally soluble at the obstructing prime, but the chart has no local point and therefore no global point. The integer norm at \(k=660370\) remains undecided.

### The negative square class is absent

Set \(p=1319\), \(S=Y^2+44\), and \(P=S^2-1775=125(t+2)\). The progression step has order \(659\) modulo \(p\). In its complete cycle, \(P\) vanishes precisely at residues \(52,161\). On both,
\[
S\equiv586\pmod p,\qquad 2S\equiv1172\pmod p,
\]
and \(1172\) is nonsquare.

In fact the local square-class image on
\[
E:\quad V^2=X\bigl((X+2S)^2-4P\bigr)
\]
is **trivial** on these classes. When \(v_p(X)\ne0\), comparing the terms of the cubic forces \(v_p(X)\) even. If \(v_p(X)>0\), the other factor is a square unit because \(4S^2-4P=7100\) is a square unit locally. If \(v_p(X)<0\), the leading term \(X^3\) forces \(X\) itself to be square. For unit \(X\) with \(X+2S\ne0\bmod p\), the other factor reduces to a nonzero square, again forcing \(X\) square. The remaining case \(X\equiv-2S\bmod p\) is also square, since both \(-1\) and \(2S\) are nonsquares. The \(X=0\) torsion class is \(7100\), and the identity class is trivial.

Thus \(E(\mathbb Q_p)\) has no \(X=-a^2\ne0\), exactly the class required by the moving chart. This conclusion holds at every valuation depth in the two classes.

### Raw norm versus chart obstruction

- **No raw norm at \(k=52\).** The exact residue is \(t+2\equiv451p\pmod{p^2}\), so the inert valuation is odd.
- **Local raw norm, but no local or global chart point, at \(k=660370\).** Here \(t+2\equiv761p^2\pmod{p^3}\). The unit \(761\equiv1+985^2\bmod p\) lifts to a two-square representation over \(\mathbb Q_p\). Yet \(2S\) is still nonsquare, so the chart is insoluble there. The same distinction holds throughout \(k\equiv660370\pmod{1146502499}\).

The first lift digits \(j\), writing \(k=b+659j\), are \(1002\) for \(b=52\) and \(241\) for \(b=161\). The normalized derivatives are \(182,-182\bmod p\), so each branch has one \(p\)-adic root and valuation \(1+v_p(j-j_*)\). Consequently this prime excludes the chart on a proportion \(2/659\) of the orbit. The raw-norm parity test excludes only \(2p/[659(p+1)]\). The difference consists of even-valuation indices that still fail the chart.

I selected the prime via the required trace relation \(S^2=1775\), the nonsquare sign of \(2S\), and membership in the actual Pell step subgroup. The exponent progression was unchanged. I reran the complete 47-negative verifier, and the standalone replay checks the exact \(e=73\) residue on the named class. No GitHub writes were made.


Run `python -I -S check.py`. This chart-specific local result is not a raw norm obstruction when the indicated valuation is even. For the full unchanged negative chain see [#848](https://github.com/Samsen879/a303656/pull/848).
