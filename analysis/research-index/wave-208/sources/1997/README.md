# Reduce the full 7-adic word to exact component characters

**For every squarefree septic reduction coprime to \(q=X^2+2X+2\), the ordinate already forces \(v_7(S(t))\) even.** The simple branch at \(X-2\) therefore contributes no independent parity condition. After the ordinate test, the full sextic test at \(7\) is exactly one bit, \(\chi_q(\bar S)=+1\).

The literal \(G\) contributes **two further, independent bits**. On the mixed partition \(3+1^4\), I verified all four sign pairs for those two bits using irreducible integer septics that have a \(7\)-adic ordinate and pass every sextic component test at \(7\). One passes both new bits. This is a local result. **The original \(T\) and \(C\) remain UNKNOWN.**

### Exact component criterion at \(7\)

Let \(S\) be a monic degree-seven support integral at \(7\), coprime to \(H(X)=(t-X)G(X)J(X-t)\), with squarefree \(\bar S\) coprime to \(q\). Assume \(H\) is square in \(\mathbb Q_7[X]/S\). Write \(g_2,g_{20}\) for the degree-two and degree-twenty factors of \(\bar G\). The replay verifies that \(\bar G\) is squarefree with factor degrees \(1,1,2,3,20\).

For a branch root \(\beta\ne t\), the split-word argument forces \(S(\beta)/S(t)\) to be square in \(\mathbb Q(\beta,i)\). The following tests are **equivalent to all of those component ratios being square over \(\mathbb Q_7(i)\)** under the stated hypotheses.

| Component | Test |
|---|---|
| Sextic | \(\chi_q(\bar S)=+1\) |
| \(G\), degree 20 | \(\chi_{g_{20}}(\bar S)=+1\) |
| \(G\), degree 2, \(g_2\nmid\bar S\) | \(\chi_{g_2}(\bar S)=+1\) |
| \(G\), degree 2, \(g_2\mid\bar S\) | \(\displaystyle\chi_{g_2}\!\left(\frac{\bar S/g_2}{\bar H/g_2}\right)=+1\) |

Here \(\chi_f\) is the quadratic character in \(\mathbb F_7[X]/f\). The quotient in the last row is a unit there.

**Parity at the simple branch.** If \(X-2\) is absent, \(S(t)\) is a unit. Otherwise let \(\alpha\) be the simple rational \(7\)-adic root near \(t\), and put \(d=\alpha-t\), \(n=v_7(d)=v_7(S(t))\). At \(n=1\), \(H(\alpha)/d^6\) reduces to the nonsquare \(-25\). For \(3\le n\le7\), \(G(t+d)\) has leading term \(G(t)\) and \(J(d)\) has leading term \(J_1d\). After removing the valuation, the unit of \(H(\alpha)\) is \(3(d/7^n)^2\bmod7\), also nonsquare. For \(n\ge9\), \(J_0\) dominates and \(v_7(H(\alpha))=n+18\), so \(n\) must be even. The remaining depths \(2,8\) are even. Thus \(S(t)\) becomes square over \(\mathbb Q_7(i)\).

**Sextic.** At \(q\), \(S(\beta)\) is a unit and the local field already contains \(i\), giving the first bit. The other sextic roots have \(v_7(\beta-t)=8\) in a rational component and \(8/3\) in a totally ramified cubic. If \(X-2\) is absent, both ratios are principal units. If it is present, only the factor \((\beta-\alpha)/(t-\alpha)\) affects valuation. In the cubic its normalized valuation is \(0\) or \(8-3n\), always even. At the rational root it is \(0\) or \(8-n\) except at \(n=8\). At that tie, the ordinate forces \(v_7(\beta-\alpha)\) even, because the other three small sextic roots contribute total valuation \(8\) and \(G(\alpha)\) has valuation \(2\). Units in both components become squares after adjoining \(i\).

**\(G\).** Its simple root near \(t\) has distance valuation \(2\) from \(t\). If \(X-2\) is present, an even \(n>2\) gives ratio valuation \(2-n\), and at \(n=2\) the ordinate forces even valuation of the distance to the \(G\)-root, since \(v_7(J(d))=8\). If \(X-2\) is absent, the ratio is a principal unit. At the other odd-degree \(G\) factors, units become squares after adjoining \(i\), and the ordinate forces even valuation if the support meets the simple branch.

For an even-degree \(G\) factor absent from \(\bar S\), the test is directly the character of \(\bar S\). The only one a septic can meet is \(g_2\). Let \(B\) be its monic lift in \(G\), \(\beta\) a root, and \(\alpha\) the corresponding root of the actual support factor \(F\). Since \(H(\alpha)\) is square and the branch is simple, the square class of \(\alpha-\beta\) is that of \(H'(\beta)^{-1}\). Also \(F(\beta)/(\beta-\alpha)\) reduces to \(B'(\beta)\). Multiplying by \(S/F\) cancels the derivative and gives the last row of the table. The sign is immaterial in \(\mathbb F_{49}\).


### Replay

Run `python3 -B replay.py` with SymPy. Included input is the pinned original, and the four sign combinations are tested by the replay. For squarefree septic reduction coprime to q and an actual 7-adic ordinate, the simple branch imposes parity automatically. The full branch word then uses one sextic character and two additional G characters, with four exact independent sign controls for G. Local criterion only; original T and C remain UNKNOWN.
