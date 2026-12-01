# Classify 7-adic septic reductions passing the local norm test

**The \(7\)-adic ordinate and square-resultant tests admit exactly 13 of the 15 squarefree degree partitions of a septic.** The two excluded partitions are \(2+1^5\) and \(1^7\). More generally, there is an exact criterion for **every specified monic degree-seven reduction modulo \(7\)**, including repeated factors and both branch factors of the literal sextic. Here “admits” means that some lift has both local properties. Every admitted reduction has a monic integer lift irreducible over \(\mathbb Q\).

The tests are necessary for the original Kummer target. The positive controls below supply local ordinates and local resultant squares, and **\(T\) and \(C\) remain UNKNOWN**.

### Exact criterion for a specified reduction

Write \(J_X=J(X-t)\), \(L=(t-X)G(X)\), \(H=LJ_X\), and factor \(\bar S=\prod f^{m_f}\) over \(\mathbb F_7\). Let \(\chi_f\) be the quadratic character in \(\mathbb F_7[X]/f\). The literal sextic reduction is
\[
\bar J_X=4(X-2)^4q,\qquad q=X^2+2X+2,
\]
where \(q\) is irreducible. Apply these rules:

| Residual factor \(f\) | Condition for an ordinate lift | Contribution to the resultant sign |
|---|---|---|
| \(f\nmid\bar J_X\), \(\chi_f(H)=-1\) | \(m_f\) even | \(\chi_f(J_X)^{m_f}=+1\) |
| \(f\nmid\bar J_X\), \(\chi_f(H)=1\) or \(0\) | Any \(m_f\) | \(\chi_f(J_X)^{m_f}\) |
| \(f=q\) | Any \(m_f\) | \((-1)^{m_f}\) |
| \(f=X-2\), present | Any \(m_f\) | Either sign is attainable with even resultant valuation |

The reduction is admissible exactly when the multiplicity conditions hold and the signs can multiply to \(+1\). In particular, when \(X-2\) is present it can supply either sign. When it is absent the indicated product must already be \(+1\).

**Necessity.** A local field component above \(f\) of degree \(d=\deg f\) has residue degree \(dh\) and ramification index \(e\). The sum of \(eh\) over those components is \(m_f\). An ordinate above a nonsquare unit requires \(h\) even. For a unit, the character of its norm to \(\mathbb Q_7\) is the base residue character raised to \(eh\), which gives the first two rows. Above \(q\), \(J_X=H/L\) has the square class of \(L\) whenever the ordinate exists. The replay checks \(\chi_q(L)=-1\). This gives both an even norm valuation and the indicated sign at \(q\).

**Sufficiency.** A square-unit factor can be lifted in the unramified field of degree \(d\), and repeated lifts can be chosen distinct. For a nonsquare unit, use unramified fields of degree \(2d\), with one component per pair of copies of \(f\). Explicitly, if \(\alpha\) lifts a root in the degree-\(d\) subfield and \(\gamma\) has residue outside that subfield, \(\alpha+7\gamma\) generates the degree-\(2d\) field and reduces to a root of \(f\). Its ordinate is a square unit there. For a zero of \(H\) away from \(X-2\), the relevant branch root is simple. In the unramified field, Hensel lifting \(H(X)=7^2u^2\) for distinct nearby units \(u\) supplies the required components, including those at \(q\).

At \(X-2\), the two literal rational abscissae \(t+3\cdot7^2\) and \(t+6\cdot7^8\) have square ordinates and opposite sextic unit signs, with even sextic valuations. Each has an open neighborhood preserving these properties. Choosing distinct abscissae in the two neighborhoods realizes either aggregate sign for any positive multiplicity.

These constructions give separable local lifts with nonzero square ordinates. Their field components and square classes persist under sufficiently close coefficient approximation, by Hensel lifting near the distinct roots and their conjugates. CRT can therefore impose Eisenstein at \(2\) at the same time.

### Degree partitions and a strict mixed control

In squarefree reduction the only allowable linear residues are \(1,2,3,4\). This excludes the two partitions with more than four linear factors. For all others, the replay certifies the required supply of ordinary factors. Degrees \(3\) through \(7\) have both signs available, with two choices of each sign in degree \(3\). Degree \(2\) has three negative choices and one positive choice. When there is no factor of degree at least three, the two remaining partitions are \(2^3+1\) and \(2^2+1^3\). For the former use three negative quadratics and one negative linear factor. For the latter use one quadratic of each sign and three negative linear factors.

The partition \(3+1^4\) uses cubic \(X^3+2\) and linear residues from \(1,10,4,t+6\cdot7^8\). All components have local ordinates and their sextic signs multiply to \(+1\). Replacing the last abscissa by \(t+3\cdot7^2\) preserves the ordinates and changes the resultant to a nonsquare. The code constructs an Eisenstein-at-\(2\) integer septic for each control.


### Replay

Run `python3 -B replay.py` with SymPy. Exact necessary and sufficient criterion for a specified residual reduction to admit a local ordinate and a local square resultant in some lift. Exactly 13 of 15 squarefree degree partitions admit such lifts. This is only a local classification, not a rational Kummer solution.
