# Minimum-support original-row ideal certificate in a different native region

A different native region gives a sharp original-row certificate. In chart \(\alpha=7\), at \(w=(1,0)\) with raw \((\eta_0,\eta_1)\equiv(2,5)\pmod{11}\), I verified
\[
\boxed{F_{29}-55F_{27}\equiv 11^9\pmod{11^{10}}}
\]
on the entire regular graph over that congruence region. The earlier regions had right-hand side \(2\cdot11^9\). The new region contains a genuine ninth-layer fibre with exactly \(11^{31}\) original roots and **zero** tenth-layer lifts. Two residual rows are necessary for a constant certificate on this region, even with variable integral multipliers. [#223 native chart](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template) · [Earlier matched lines](https://github.com/Samsen879/a303656/pull/253)

### Portable original-equation criterion

Let \(F_R\) be regular original rows with a unit Jacobian block in original coordinates \(I\). For a point \(x\) in the chosen congruence region, let \(\bar x\) have the same free coordinates and lie on the regular graph modulo \(p^L\). Suppose a combination \(C\) of original rows satisfies \(C(\bar x)\equiv p^h u\pmod{p^L}\) throughout the graph region, where \(h<L\) and \(u\) is a unit.

Telescoping the original polynomials in the coordinates \(I\) gives integral divided-difference matrices
\[
F_R(x)-F_R(\bar x)=A(x_I-\bar x_I),\qquad
C(x)-C(\bar x)=b(x_I-\bar x_I).
\]
Since \(A\) reduces to the unit Jacobian block, the original-equation certificate is
\[
\boxed{C(x)-bA^{-1}F_R(x)\equiv p^h u\pmod{p^L}.}
\]
This proves membership of the nonzero constant in the original row ideal on the specified physical region. Changing the reduced coordinates leaves the certificate valid. If the original regular rows are already divisible by \(p^\nu\) throughout the region, the correcting multiplier \(bA^{-1}\) only needs precision \(p^{L-\nu}\).

For the native test, \(p=11,\ L=10\), and \(C=F_{29}-55F_{27}\). The graph certificate uses row 27 modulo \(11^9\) and row 29 modulo \(11^{10}\). The original parent is fixed modulo \(121\), so precision \(11^8\) suffices for the regular-row multipliers. The graph condition matters. Changing original coordinate \(8\) by \(121\) at one verified graph point changes the uncorrected combination to \(5\,728\,218\,045\bmod11^{10}\), and breaks a regular equation.

### Native controls and exact scope

The new fibre has normalized \((U,V,A,B,Z)=(1,0,1,0,0)\) in chart \(\alpha=7\). Its ninth-digit matrix has rank three and the digit \((6,6,8,0,0,0,0)\) reconstructs an original root modulo \(11^9\). The four free ninth digits each have \(11^{27}\) original representatives, giving \(11^{31}\) roots. The witness also shows that any constant in the original row ideal modulo \(11^{10}\) must be divisible by \(11^9\). Together with the certificate, this identifies the intersection with the constant ring exactly as \((11^9)\).

For minimality, three original graph points cover the following zero sets among the eight residual rows. The 25 regular rows vanish at all three points.

| Control | Original residual rows vanishing modulo \(11^{10}\) |
|---|---|
| Fixed head, zero tail | \(29,30,31\) |
| Fixed head, \(\eta_5=1\), other tail coordinates zero | \(28,30,31\) |
| Corrected ninth-layer point | \(14,15,26,27,30,31\) |

Every single original row therefore vanishes somewhere in the region. Any integral multiplier of that row, even with arbitrary regular-row corrections, vanishes at that point too. A nonzero constant certificate needs at least two residual rows, and rows 27 and 29 attain that bound.

### Replay

The graph identity is verified on 56 coefficient nodes. In the seven variables \(\eta=(2+11y_0,5+11y_1,y_2,\ldots,y_6)\), original free-coordinate increments have valuations at least \(4,4,3,3,3,3,4\). Integral Taylor expansion of the unit graph leaves terms of degree at most three modulo \(11^{10}\), with cubic terms confined to \(y_2,\ldots,y_5\). This is a downward-closed monomial set, and its Newton interpolation factorials are units. The 56 checks therefore prove the identity for the whole region. [Frozen evaluator and replay dependencies](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [Eighth-layer graph](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent)

Put those two directories and the linked #223 directory on `PYTHONPATH`. Run `python -B row_ideal.py /path/to/r11_seventh_native_rankzero/frozen`.


Run `python3 -B row_ideal.py frozen` with the pinned sources linked above on the Python path. Interpret the ideal in the ring of original-coordinate local functions modulo the prescribed precision on the specified congruence region (equivalently with per-residue local coefficients). The regular graph may be used to define the divided-difference correction; the argument does not assert a global polynomial certificate for every parent. Since the regular-coordinate block is a unit throughout the region, graph uniqueness holds modulo the target precision, and the nonzero constant obstructs every true original root in that region.

The lower support argument is specifically about one residual row and arbitrary regular rows: each candidate has an explicit point on the graph where the residual and all regular rows vanish at target precision, so no coefficient choice can produce a nonzero constant there. That does not exclude two-row certificates other than the displayed one.
