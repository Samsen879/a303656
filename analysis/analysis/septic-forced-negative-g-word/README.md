# Force the negative G-field square and constrain septics at 7 and 11

**The literal \(G\)-field word has a forced sign over \(\mathbb Q\).** Retaining that sign gives a new obstruction at \(11\): a septic with six nonintegral roots cannot realize the target, even if its ordinate and both sextic word components pass there. It also sharpens the condition at \(7\): the integral reduction must contain \(X-2\).

I constructed two irreducible rational supports with the **same coefficient denominator** \(7^2 11^{12}\) and the same passing signed components at \(7\). Both have an ordinate and pass both sextic components at \(11\). The support with four nonintegral roots at \(11\) passes all five signed \(G\)-components there. The support with six fails two of them. These are local controls. **The original \(T\) and \(C\) remain UNKNOWN.**

### Why the sign is forced

Let \(S\) be a monic rational septic coprime to \(H=(t-X)G(X)J(X-t)\), with an actual rational ordinate and the designated word. For a root \(\gamma\) of \(G\), put \(\eta_G=S(\gamma)/S(t)\). The split-prime word argument gives \(\eta_G\) square in \(\mathbb Q(\gamma,i)\), hence a square or a negative square in \(\mathbb Q(\gamma)\). The literal \(G\) is irreducible of degree 27. The sextic word likewise forces \(R_J=\operatorname{Res}(S,J(X-t))\) to be a rational square, as established previously. Now
\[
\operatorname{Res}(S,H)
=S(t)\operatorname{Res}(S,G)R_J
=-S(t)^{28}N_{\mathbb Q(\gamma)/\mathbb Q}(\eta_G)R_J.
\]
The left side is a nonzero rational square because it is the norm of the ordinate squared. The extension degree is odd, so the identity forces
\[
\boxed{-S(\gamma)/S(t)\in\mathbb Q(\gamma)^{\times2}.}
\]
Over an odd-residue-degree component at an inert prime, the minus sign matters.

### Exact test at \(11\)

The literal \(H\) has squarefree reduction of degree 34 at \(11\). The branch \(t\) is simple, \(G\) has factor degrees \(1,3,3,7,13\), and \(J(X-t)\) has factor degrees \(2,4\).

As at \(7\), strip off the negative Newton slopes and write \(B\) for the monic integral part. Each outer component must have even residue degree for the ordinate. It contributes a square sextic norm and only principal units to the branch ratios. For each simple branch factor \(f\) of \(\bar H\), set
\[
m_f=v_f(\bar B),\qquad
c_f=\chi_f\!\left((-1)^{m_f}
     \frac{\bar B/f^{m_f}}{(\bar H/f)^{m_f}}\right).
\]
The derivative cancellation proves that this is the unit sign of \(B(\beta_f)\), with even valuation, whenever the ordinate exists. The formula holds at arbitrary residual multiplicity. In particular \(c_{X-\bar t}\) is the unit sign of \(B(t)\).

The signed tests are then exactly
\[
c_f c_{X-\bar t}=-1\quad(f\mid\bar G),
\qquad
c_f=+1\quad(f\mid\overline{J(X-t)}).
\]
The second formula uses the even residue degrees, where a rational unit and \(-1\) are squares. With six outer roots, \(B\) is linear. The only linear residue with an ordinate and both sextic signs positive is \(3\). Its five \(G\)-ratio signs are \((+,-,-,-,+)\), in the factor order checked below. Thus six outer roots are excluded **by the signed \(G\) word**, at every coefficient depth.

At \(7\), use the rational \(G\)-root \(\gamma_0\) near \(t\), with \(v_7(\gamma_0-t)=2\). If \(X-2\) is absent from \(\bar B\), then \(B(\gamma_0)/B(t)\) is a principal unit. This contradicts the forced negative sign. The same conclusion holds after restoring any outer factors, whose ratios are principal units.


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. Exact resultant sign forces minus S(gamma)/S(t) square over the degree-27 G field. This adds signed local tests, excludes six negative Newton roots at 11, requires an integral factor X-2 at 7, and distinguishes actual rational same-denominator controls. Original T and C remain open.
