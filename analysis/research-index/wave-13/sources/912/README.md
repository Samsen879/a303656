# Coupled critical-slope quotient ribbons beyond a rectangular hull

Follows #904 and #907. In the stated |V| ≥ 10g sector, the result bounds cover complexity and per-slope multiplicity only. It neither estimates the remaining native floor sums nor provides a native witness. The small exact comparison uses its own physical marks and rational projection ribbon, and is checked by an independent exhaustive oracle. Run `python3 -I -S -B verify.py`.

**A slope-dependent ribbon removes the rectangular saturation from #907 on the part of either native critical disk with \(|V|\ge10g\).** It works at the original disk precision, without enumerating deeper \(5\)-adic prefixes. Each slope has at most one vertical candidate after the ribbon and literal residue cell are intersected. A floor sum counts those candidates jointly. I do not have a native bound on how many slopes pass that count.

### A certified ribbon for the actual quotient

Use the complementary ordinary-height chart and put
\[
S=T/g,\quad x=s/S,\quad \Delta=\delta/g^2,\quad
y=Y/g,\quad v=V/g,\quad \kappa=k/625 .
\]
Fix the sign \(\sigma=\operatorname{sgn}V\) and retain the sector \(|V|\ge10g\). The real bounds give \(1/280<|x|<1/100\), \(S>10^{12}\), \(S^2<g\), \(|X|<100g\), and \(|k|<78400g/S\).

Set \(y_0=1/(2x)\). The exact equations \(2(X+sY)=T-1-s^2\) and \(Y^2-V^2=\delta+2kW_0-k^2\) give
\[
|y-y_0|<28001/S,\qquad
|v^2-(y_0^2-\Delta)|<2\cdot10^7/S.
\]
Consequently \(z=\sqrt{y_0^2-\Delta}>9\) on this sector, and \(|v-\sigma z|<2\cdot10^6/S\). Substitution into the actual identity \(ks=p+V-Y\) gives the ribbon
\[
\boxed{\left|\kappa-\mathcal K_\sigma(s)\right|<10^6g/S^2},
\qquad
\mathcal K_\sigma(s)=\frac{g}{625S}\frac{r+\sigma z-y_0}{x}.
\]
This enclosure retains the dependence of the quotient coordinate on the slope.

On each signed slope interval with \(z\ge9\), direct differentiation gives \(|\mathcal K_\sigma''(s)|<4\cdot10^{10}g/S^3\). For example, \(|y_0'|\le39200\) and \(|y_0''|\le280^3\), with derivatives taken in \(x\). Inserting these bounds in \(z'=y_0y_0'/z\) and differentiating once more gives the stated bound. Thus a secant on an interval of length \(h\) has error at most \(5\cdot10^9gh^2/S^3\).

### Join the ribbon and the physical cell

At the native critical-disk precision \(b=\lfloor\nu/10\rfloor+1\), #904 gives an affine residue for \(\kappa\bmod5^{3b}\). Join it with the paired \(s,\kappa\bmod M\) from a literal six-mark cell. On its slope progression the result is \(u+vj\bmod P\), where \(P=M5^{3b}\).

Partition the real slope interval into segments of length at most
\[
h=\sqrt{\frac{PS^3}{10^{12}g}} .
\]
Using integer segment lengths loses at most a factor of two in the cover size. The secant error is at most \(P/200\), the intrinsic ribbon error is less than \(P/100\), and rational endpoint enclosures can be taken within \(P/100\). The resulting rational affine ribbon has half-width less than \(P/32\). In particular:

- Per signed slope interval, the cover uses at most \(2+2\cdot10^6\sqrt{g/(PS)}\) segments.
- At each slope, at most one integer \(\kappa\equiv u+vj\bmod P\) lies in the ribbon, even in the \(r=104\) cell where the single box saturated.
- For affine lower and upper edges \(L(j),U(j)\), the exact count is
  \[
  \sum_j\left[
  \left\lfloor\frac{U(j)-u-vj}{P}\right\rfloor+
  \left\lfloor\frac{u+vj-L(j)}{P}\right\rfloor+1
  \right].
  \]
  Clearing rational denominators reduces this to two Euclidean floor sums. A zero rejects the entire segment for that coupled cell.

A ribbon hit still requires the full depth-two lift, \(q=F/p\), all six marks, and exact norm and rotation checks. The region \(|V|<10g\) remains outside this derivative bound. The cover cost is a proved bound, and no native pruning rate or existence claim follows from it.

### Independent finite comparison

I checked a different actual \(3,5\) fixture with labels
\[
(3^9+5^9,\ 1+5^7,\ 3^5+5^3),\qquad G=2,\quad p=46\cdot25.
\]
The comparison uses exact rational secants of the elementary \(W_0\)-projection bounds in the sector \(V\le-100\), and the full depth-two residue. Its six marks are \((13,1,26,101,102,47)\) at the original six moduli. An independent exhaustive oracle gives the same results:

| Signed slope interval | Ribbon leaves checked | Exact marked result |
|---|---:|---|
| \([18,3000]\) | 65 | \(s=18,\ k=-17,\ n=2596834\) |
| \([-3000,-18]\) | 78 | Empty |

The positive target is ordinary-height for this fixture. Its three rotated normalized pairs are \((-498,-253),(895,-677),(912,-683)\). The comparison verifies the floor-sum and exact leaf machinery. It does not estimate native pruning.

