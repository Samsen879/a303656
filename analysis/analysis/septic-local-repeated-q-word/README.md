# Correct the original sextic word at repeated quadratic branches

**Meeting the quadratic sextic branch \(q=X^2+2X+2\) replaces the ordinary residue test by an exact corrected character.** The correction works at arbitrary multiplicity, including ramified support components. Together with the previous \(G\)-component tests it completes the three-bit criterion at \(7\) for septics whose reduction is squarefree away from \(q\).

Two irreducible mixed septics below have \(7\)-adic ordinates, square sextic resultants in \(\mathbb Q_7\), and positive \(G\)-bits. One passes the corrected \(q\)-bit and one fails it. A third control passes with a repeated \(q\). **The original \(T\) and \(C\) remain UNKNOWN.**

### Exact correction at \(q\)

Let \(S\in\mathbb Z_7[X]\) be monic and separable, coprime to \(H=(t-X)G(X)J(X-t)\), and suppose \(H\) is square in \(\mathbb Q_7[X]/S\). Write
\[
\bar S=q^m U,\qquad q\nmid U,\qquad D=\bar H/q.
\]
The literal \(q\) is a simple branch factor. If \(\beta\) is the corresponding root of \(J(X-t)\), its field \(E=\mathbb Q_7(\beta)\) is unramified quadratic and contains \(i\). The exact condition at this component is
\[
\boxed{\quad
\frac{S(\beta)}{S(t)}\in E^{\times2}
\quad\Longleftrightarrow\quad
v_7(S(t))\ \text{even and }\ \chi_q(U)=(-1)^m .
\quad}
\]
The split-prime word argument makes the left side necessary for the original target. The formula itself is local.

To prove it, separate the roots of \(S\) above the two residues of \(q\) over \(E\). For each root \(\alpha\) reducing to \(\bar\beta\), simplicity of the branch and the ordinate give
\[
[\beta-\alpha]=[-H'(\beta)^{-1}]
\quad\text{in }E(\alpha)^\times/E(\alpha)^{\times2}.
\]
Indeed \(H(\alpha)/((\alpha-\beta)H'(\beta))\) is a principal unit. Take norms to \(E\) over the irreducible factors in this cluster. Their degrees sum to \(m\), so their contribution has the square class of \((-H'(\beta)^{-1})^m\), with even valuation. The opposite cluster contributes the unit with residue \((\bar\beta-\bar\beta')^m\), and the other roots contribute \(U(\bar\beta)\). Since
\[
H'(\beta)\bmod7=q'(\bar\beta)D(\bar\beta),\qquad
q'(\bar\beta)=\bar\beta-\bar\beta',
\]
the derivative cancels, leaving the unit square class of \(U(\bar\beta)/D(\bar\beta)^m\). The replay checks \(\chi_q(D)=-1\). Rational \(7\)-adic units become squares in \(E\), so dividing by \(S(t)\) adds only the stated parity test.

For a septic squarefree away from \(q\), the earlier ordinate argument at the simple \(X-2\) branch still makes \(v_7(S(t))\) even. The other sextic components and the two \(G\)-bits have the same tests as before. The repeated cluster at \(q\) evaluates to a unit at each of those other residues, so it introduces no additional valuation condition there. For multiplicities elsewhere, the boxed \(q\)-test remains exact, but the full three-bit equivalence here has only been proved for reductions squarefree away from \(q\).

### Exact mixed controls

| Reduction | Cubic factor | \(v_7(S(t))\) | Corrected \(q\) | \(G_2,G_{20}\) |
|---|---|---:|---:|---:|
| \(q f(X-1)(X-2)\) | \(X^3+2X^2+1\) | 2 | \(+\) | \(+,+\) |
| \(q f(X-1)(X-2)\) | \(X^3+4X^2+3X+1\) | 8 | \(-\) | \(+,+\) |
| \(q^2 f\) | \(X^3+3X^2+2X+2\) | 0 | \(+\) | \(+,+\) |

All three are monic integer septics, Eisenstein at \(2\). The replay constructs the local quadratic factors by lifting solutions of \(H(X)=49\), and also \(H(X)=196\) in the repeated case. Those two solutions have distance valuation \(2\), so the CRT lift preserves both components. Each \(q\)-component contributes even valuation and negative unit sign to the sextic resultant, since \(J(X-t)\) there has the square class of \(L=(t-X)G(X)\), whose norm sign is negative. The remaining signs cancel it in every row.


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. Exact corrected 7-adic character at q for arbitrary multiplicity, including ramified support components. Repeated-q control and two irreducible mixed pass/fail controls replayed. Completes the three-bit equivalence for septic reductions squarefree away from q; global T and C remain open.
