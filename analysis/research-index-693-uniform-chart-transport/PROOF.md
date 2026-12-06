# #693: transport of original row residues on the fixed q=4 chain

Fix the eleven native index-76 parents of #345/#693 with
\(p=11,\ q=4,\ \beta=4+3\alpha\bmod p,\ 0\le\alpha<p\), labels
(1740,1722,1688,1362), twist 1 and gauge \(x_0=1\).
The result is a digit-coordinate bijection between the original
mod-\(p^{10}\) root sets in the 121 specified charts. It preserves
the literal original row-28 next digit, and can match all 33 next
digits on representatives with the first 25 original unit rows
solved at precision \(p^{11}\). It uses the fixed signed matching
from #3408 and the original reductions from #334. The new check
is the precision of the two omitted unit-pivot digits.

## Abstract transport contract

**Coverage and low labels.** Both charts must exhaust their original
roots by an invertible description in free original coordinates and
unit pivot graphs. To pair entire charts over a specified low map,
that map must biject their eligible low roots with the same number
of free digits above each. For carry-only transport the low map must
preserve the carried value. Constancy on an affine low branch is a
convenient way of proving this when only the branch label is transported.
Pointwise equality on a finer matching also suffices.

**Active digits.** On the eighth-layer hyperplane write
\(y=Y(w)+p e\eta\), \(H=pK\), where \(p^7H\) is the original six-row
residual after the two pivots. The active rows of \(K\bmod p\) are
\(C_{14}(w)+M(w)\eta,\ C_{15}(w)\). The first low normal digit is
\(-C_{14}/M\) on the root gate. For a tangent index \(i\) with
\(t_i=\partial_i C_{15}\ne0\), the block on \((w_i,\eta)\) is
\[
\begin{pmatrix}\partial_i(C_{14}+M\eta)&M\\ t_i&0\end{pmatrix}.
\]
If \(-Mt_i\) is a unit, the adjustment by \(p^k\) in these two
normalized digits gives exactly the required two linear corrections
modulo \(p^{k+1}\), with the other three tangent digits free. Its
Jacobian stays fixed at a low point. With the precision in #334,
\(k=1\) restores the mod-\(p^{10}\) root, and \(k=2\) can select
the original row-14 and row-15 digits at \(p^{10}\).
Invertibility is necessary for this **arbitrary-residual, unique
two-pivot prescription**. A singular example can still have a
different pairing. In particular \((u,v)\) and \((u,v^2)\) have
the same low root and can be assigned the same low carry, but
have different numbers of lifts modulo \(p^2\).

**Original-row readback.** Constancy of the reduced row-28 carry
must survive the omitted high unit-pivot digits. For fixed labels
it suffices that those digit directions have zero projection to
row 28 at the next precision. More generally their readbacks
would have to be matched as part of the labels. To transport
the whole residual vector, account for every visible direction.
Identical unit columns are sufficient for copying their labels;
a nonzero scaling can instead be absorbed in the corresponding
digit. Preserve all original free digits when restoring each pivot.
Taking the entire vector returned by a reduced Schur graph may
truncate free digits, as the native #3421 control shows.

## The two original unit columns are uniform

Use the original eight-row \(G\) before the unit pivots, with
\(p^4G(t)\) the residual after the first 25 original unit rows.
Only \(G\bmod p^4\) is needed. The coefficient valuation
\(v_p(G_d)\ge 2d-4\) from the integral first graph makes its
degree-three prefix sufficient at this precision. The verifier
constructs that prefix through the native evaluator at \(p^8\)
and finds the original coarse line \(t(s)=t_0+sW_0\), once per
parent. It matches the full mod-\(p^2\) parent in #345.

On this line \(Q(s,z)=G(t(s)+pz)/p\). Work only modulo \(p^2\)
and write
\[
Q=q_0(s)+L(s)z+p\,K_2(z)\pmod{p^2}.
\]
Here \(q_0=G(t(s))/p\), \(L=DG(t(s))\), and \(K_2\bmod p\)
is the fixed quadratic part of \(G\bmod p\).
Exact substitution in the coefficient ring shows that \(q_0\)
and every column of \(L\), modulo \(p\), have support only on
row 26. In that row \(L_0=6\bmod p\), and the other slopes
are constant along the line. In particular the first full
unit column is \(6e_{26}\) on every chart.

Let \(z=(z_0,u)\). The first low pivot graph is
\(z_0=h(s)+\ell\cdot u\), with
\(h=-q_{0,26}/6\) and \(\ell=-L_{26,\mathrm{free}}/6\bmod p\).
Outside row 26, \(B=Q/p\) is insensitive modulo \(p\) to the
higher digit of \(z_0\). Its quadratic part is the restriction
of \(K_2\) to \(z=(\ell\cdot u,u)\); the verifier proves this
part vanishes outside row 26. Thus \(B\bmod p\) is affine in
\(u\). Differentiating its first free coordinate gives
\[
\frac{L_1+\ell_1 L_0}{p}
 +h\bigl(\partial_{01}G+\ell_1\partial_{00}G\bigr)
 \pmod p
\]
outside row 26, with \(L_0,L_1\) evaluated before division
modulo \(p^2\). Each entry is checked as a polynomial in \(s\);
the result is exactly \(7e_{27}\) in all eleven parents.
This uses eleven polynomial lines and a degree-two restriction
check, rather than 121 chart builds or any signed-root scan.

In original coordinates a row-26 tag \(a\) changes \(z_0\)
by \(p^5a\) and therefore adds \(6a\,p^{10}\) only in row 26.
The row-27 tag \(b\) changes the first \(u\)-coordinate by
\(p^4b\), re-solving the first pivot, and adds \(7b\,p^{10}\)
only in row 27. Their remaining digits are invisible at this
precision. The exact original row-28 Jacobian also vanishes
on the common native mod-\(p\) seed, checked using the literal
evaluator. Its next digit is therefore independent of the
chosen original representative modulo \(p^{11}\).

## Extension across the chain

On the fixed chart graph, #334 supplies the full root-gate
cover, the first-normal and rank-two hypotheses, and the
constant nonzero row-28 carries on the affine branches. #3408
supplies the signed low-label bijection, with the chart offset
\(u_\alpha+j(\alpha+1,8-2\alpha)\bmod 11\). Neither job is
replayed here. Assign each low branch the common #3408 label
and choose a basis of its two free tangent digits.

For each such branch the original roots modulo \(p^{10}\)
have exactly the following recoverable digit domains:

- two low tangent digits;
- three free first higher normalized tangent digits;
- 24 further normalized \(w,\eta\) digits;
- two unused first-pivot digits and three unused second-pivot digits.

Indeed \(x_{\rm free}=X_{\rm free}+p^2t\) and \(t=t_{\rm chart}+pz\)
give \(z\bmod p^7\). The first and second unit equations pin their
coordinates modulo \(p^5\) and \(p^4\). In the remaining five
coordinates \(y\bmod p^7\), the normal form \(Y(w)+pe\eta\) gives
\(w\bmod p^7\) and \(\eta\bmod p^6\). The two active pivots fix
two first higher digits from the first residual equations. At
the next layer one may replace the two active pivot digits by
the desired row-14 and row-15 next residues, an invertible
encoding of the same root class. A choice of bases and pivot
indices at each low point makes the tag map and its inverse
explicit. Thus each branch contributes \(p^{34}\); each chart
has twelve branches.

Copy the common low label and all free digits, including the
two active next-residue labels and the unused unit-pivot tags.
Solve the target pivots in its own chart. The active labels match
rows 14,15 and the uniform unit columns match rows 26,27.
The inherited signed map matches row 28; rows 29,30,31 vanish
at the next layer on the normalized packet. Re-solving the first
25 original rows gives chosen representatives with those unit
rows zero at \(p^{11}\). This yields a bijection of all original
mod-\(p^{10}\) root sets on the fixed 121-chart graph, preserving
the row-28 next digit and matching all 33 next residues on the
specified unit-restored representatives. No extension to other
native seeds or charts is inferred. The nonzero row-28 digit
still rules out an original root modulo \(p^{11}\).

The #3411 counterexample concerns a different quantifier. At its
off-gate point the proposed horizontal map has \(M=0\) and a
nonzero row-14 discrepancy. At its true paired root, merely
copying later digits after changing the first normal digit
leaves two original residuals. This construction uses only
eligible low roots and recomputes the higher pivot digits with
fixed free tags. It provides neither a full-domain coefficient
identity nor a fixed additive shift in the original coordinates.

## Replay

From this directory run

    python3 -I -B verify.py STAGED_ROOT

The seven public inputs, local staging paths and proof antecedents
are listed in PINS.json. The verifier authenticates the seven local
files by Git blob before running definitions. It computes the
degree-three prefix and the unit-column identities on eleven
parent lines, not any of the original signed tables or prior
carry-pair checkers. The #334 and #3408 analytic and finite
antecedents are expressly inherited.
