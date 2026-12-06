**Depth two minimizes the normalized survivor cost among uniform endpoint-legal row depths of at least two. Depth one is vacuous: all residues are legal, and it is not a competing nontrivial sieve row.** The comparison is pointwise. Every two-digit increase strictly increases the normalized weight of a shift with \(p\mid H-h\), and leaves the unit-difference weight at one. It therefore survives freezing or optimizing a common deterministic tuple.

The **raw** survival probability has a different ordering. At two genuine growing endpoint phases, deeper rows strictly lower the raw whole-box cost while raising the normalized cost. On an explicit exponent subgrid of one of those phases, the raw cost rises instead.

## Pointwise comparison and sharp bounds

At an inert prime \(p\), let \(A_e\) count the legal residues modulo \(p^e\) relative to the endpoint. Let \(C_e(\Delta)\) count the residues legal for both the endpoint and the shift, where \(\Delta=H-h\). Zero is legal. Write
\[
S_e(\Delta)=\frac{C_e(\Delta)}{A_e},\qquad
W_e(\Delta)=\frac{C_e(\Delta)}{C_e(1)}.
\]
These are the raw survival probability and the unit-normalized weight, respectively. Odd depths at least three are pullbacks of the preceding even depth.

**Every even-depth step.** Put \(\epsilon=(p-1)/p^2\). In passing from \(e\) to \(e+2\), every nonzero legal low residue retains all its lifts. The zero low residue retains a fraction \(1-\epsilon\). In the joint count, only the two low residues \(0,\Delta\) can lose lifts. Each loss is at most \(\epsilon\), even when the two residues coincide. Thus
\[
p^{-2}C_{e+2}(\Delta)=C_e(\Delta)-\eta_\Delta,\qquad
0\le\eta_\Delta\le2\epsilon.
\]
For a unit difference both losses occur in distinct cells, so \(p^{-2}C_{e+2}(1)=C_e(1)-2\epsilon\). Hence
\[
W_{e+2}(\Delta)-W_e(\Delta)
\ge
\frac{2\epsilon\bigl(C_e(\Delta)-C_e(1)\bigr)}
     {C_e(1)\bigl(C_e(1)-2\epsilon\bigr)}.
\]
At depth two, \(C_2(\Delta)>C_2(1)\) whenever \(p\mid\Delta\). The displayed inequality propagates strictness to every later step.

**Sharp comparison with depth two.** Write
\[
U=p^2-p,\quad D=p^2-2p,\quad A=U+1,\quad B=D+2.
\]
For any even \(E\ge4\), let \(\sigma\) be the legal fraction at residual depth \(E-2\), and set \(\varepsilon=1-\sigma\). Dividing the depth-\(E\) counts by \(p^{E-2}\) gives the legal count \(U+\sigma\) and the following joint counts:

| Valuation of \(\Delta\) | Joint count after division |
|---|---:|
| \(0\) | \(D+2\sigma\) |
| \(1\) | \(U\) |
| At least \(2\) | \(U+c(\Delta/p^2)\) |

Here \(c\) is the residual joint probability for a uniform residue, before conditioning on legality. The two exceptional low cells give the first two lines. In the third, only the shared zero cell needs the residual joint test. Because \(1-2\varepsilon\le c\le1-\varepsilon\), for every nonunit difference
\[
\boxed{\quad
\frac{2\varepsilon(p-1)}{B(B-2\varepsilon)}
\le W_E(\Delta)-W_2(\Delta)
\le \frac{2\varepsilon U}{B(B-2\varepsilon)} .
\quad}
\]
The lower bound is attained at valuation two, where the residual forbidden sets are disjoint. The upper bound is attained at valuation one.

The same table gives the raw signs. At valuation zero the change is \(-\varepsilon p^2/[A(A-\varepsilon)]\). At valuation one it is \(+\varepsilon U/[A(A-\varepsilon)]\). At valuation at least two it is nonpositive, with equality exactly when \(\Delta\equiv0\pmod{p^E}\). For the strictness assertion, invariance of the residual legal set under a nonzero translation would imply invariance under the subgroup it generates. That subgroup contains the last odd-valuation digit, which translates an allowed zero to a forbidden residue.

For a fixed outer panel, products of normalized weights inherit pointwise dominance, as do sums with any common nonnegative weights and minima over a common menu. In a finite menu, equality of the shallow and deep minima requires a shallow minimizer whose positive-weight survivors avoid divisibility at every deepened prime. There is also a uniform tail bound. Deepening only primes \(p>Y\) changes the normalized cost by a factor between \(1\) and \(1+O(Y^{-2})\), even if the panel grows. Indeed each local ratio is at most \(B/(B-2\varepsilon)=1+O(p^{-3})\).

## Genuine growing phases with a frozen tuple

Freeze the deterministic row \(2\bmod121\) and the uniform outer 7-row at depth two. Vary only the depth of the uniform 3-row. Use the two cofinal endpoint families
\[
H_\delta(j)=3^{4+30j}+5^{\delta+30j},
\qquad \delta\in\{0,2\}.
\]
Their initial endpoints are \(82,106\). The deterministic row is legal throughout both families.

The \(5\times55\) exponent orbit modulo \(121\) is independent of the other two filters by exponent CRT. Its surviving fraction at the frozen row is \(49/55\). Given \(d\bmod6\), the normalized 7-weight averages to \(1+6/259\), except at the unique \(d_7\) with \(5^{d_7}\equiv H\pmod7\), where it averages to one. This follows by averaging the low and high 7-hits over the full unit orbit of \(3^c\bmod49\).

On the 3-axis, the bulk has \(3^c=0\bmod3^E\). There are three \(d\)-classes with valuation zero, two with valuation one, and one whose \(5^d\) matches \(H\bmod9\). In that last class the residual difference is uniform, so its residual joint probability averages to \(\sigma^2\). On the \(82\) phase, \(d_7\) belongs to the valuation-zero sector. On the \(106\) phase it belongs to the valuation-one sector.

The resulting exact leading coefficients, per exponent pair before filtering, are:

| Endpoint phase | Depth at 3 | Normalized | Raw |
|---|---:|---:|---:|
| \(82\) | 2 | \(6286/6105\) | \(898/1419\) |
| \(82\) | 4 | \(2416736/2252745\) | \(2416736/3895155\) |
| \(106\) | 2 | \(31409/30525\) | \(4487/7095\) |
| \(106\) | 4 | \(2414279/2252745\) | \(2414279/3895155\) |

For every fixed even depth, the coefficient also holds for **distinct shifts strictly below \(H\)** along these families. The upper edge and the initial nonunit segment cost \(O(C+D)\) labels. Distinct-shift loss is \(o(CD)\). To see this, isolate the two dominance regions where one power is at most \(\epsilon\) times the other. Each is injective by disjoint intervals around its dominant powers. Cross-region collisions require \(c\log_5 3\) to approach an integer within \(\log_5(1+\epsilon)\). For any fixed block length, irrational spacing and sufficiently small \(\epsilon\) allow at most one such \(c\) per block. The comparable-power region costs \(O_\epsilon(C+D)\). The weights are bounded at fixed depth, so these losses preserve the coefficient.

The normalized phase gap \(82-106\) grows from \(7/10175\) to \(91/83435\). More generally it is
\[
\frac{49}{55}\frac{1}{259}\left(\frac6{3+2\sigma}-1\right),
\qquad
\sigma=\frac34+\frac1{4\cdot3^{E-2}},
\]
so every deeper even step amplifies it. The raw subgrid \(d\equiv0\pmod6\) on the \(106\) phase consists entirely of valuation-one labels beyond the initial segment. Its raw contribution per original grid point rises from \(259/2365\) to \(16317/144265\). Thus the raw whole-box decrease relies on the mixture of valuation sectors.

## True endpoint-class control

Every finite tuple of endpoint-legal residues is realized by infinitely many integers \(n=H+x^2+y^2\). For a unit modulo \(p\), the square set and its translate by the unit each have size \((p+1)/2\), so they intersect and give two square coordinates. One coordinate is a unit and lifts digit by digit. Scale by half the even valuation, use zero coordinates for the zero residue, then apply CRT to the coordinates.

For the actual shifts \(H=106,\ h=34=3^2+5^2\), the two integers
\[
1191247=106+210^2+1071^2,\qquad
337471=106+126^2+567^2=34+294^2+501^2
\]
share residues \((7,8,2)\) modulo \((9,49,121)\). At depth four the first rejects \(h\), since \(1191247-34\equiv27\pmod{81}\). The second has a true representation with shift \(34\). This certifies a real distinction between two lifts of the same shallow class. The expected-cost theorem leaves witness existence for an arbitrary prescribed \(n\) open.


### Replay

Run `python -B depth99.py`. This published scope is limited to the mathematical hypotheses above.
