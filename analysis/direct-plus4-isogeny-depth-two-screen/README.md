# A depth-two order screen across direct +4 elliptic charts

**The direct \(+4\) family has an exact depth-two order screen.** Modulo 179, the \(t+32\) gate survives in 12 pairs of elliptic index classes. Each pair has exactly one exceptional lift modulo \(46\cdot179\) at which the Pell order must gain a factor of 179. The literal chart \([190]P\) is exceptional: its whole conic has a valuation-one point, but every Pell subgroup of prime-to-179 order modulo \(179^2\) misses the gate. This is an order obstruction on an actual chart. The global unit orders of \([10]P\) and \([190]P\) remain undecided. [Earlier single-chart tests](https://github.com/Samsen879/a303656/pull/569)

### Exact screen

Let \(k\) be the elliptic index, \(P=(25,100)\) on \(y^2=x(x^2-70x+1525)\), and \(\lambda_k=(90-x([k]P)-1525/x([k]P))/4\). Apply the 2-isogeny with first coordinate \(x'=x-70+1525/x\). Its image of \(P\) is \(Q=(16,-144)\) on
\[
E':\quad y'^2=x'(x'^2+140x'-1200),\qquad
\lambda_k=(20-x'([k]Q))/4.
\]
The order of \(Q\) modulo 179 is 46. Write \(k=\pm(r+46j)\) with \(0\le r\le23\).

For a genuine integral Pell chart, let \(h,H\) be the orders of the specified global norm-one unit modulo 179 and \(179^2\). For each row below, the gate \(v_{179}(t+32)=1\) is reachable exactly when \(d\mid h\) and, if \(j\equiv j_*\bmod179\), \(H=179h\). All other \(r\) fail on the whole local conic.

| \(r\) | \(\lambda_k\bmod179\) | Required \(d\) | Exceptional \(j_*\) |
|---:|---:|---:|---:|
| 2 | 83 | 89 | 113 |
| 3 | 142 | 89 | 68 |
| 6 | 16 | 89 | 4 |
| 8 | 91 | 45 | 13 |
| 9 | 124 | 89 | 54 |
| 10 | 139 | 89 | 163 |
| 11 | 95 | 89 | 170 |
| 13 | 137 | 180 | 60 |
| 14 | 45 | 89 | 124 |
| 16 | 55 | 15 | 161 |
| 20 | 125 | 89 | 22 |
| 22 | 23 | 60 | 120 |

This is also the **joint** screen for the two shields and the gate whenever \(6\mid k\), or whenever the 179 row is split (\(d=89\)). If \(6\mid k\), the pole of the parameter at 31 rules out unit \(Z\) on the whole conic. Its dominating term in \(1+\lambda_kZ^2\) would have the square class of \(-1\). If \(6\nmid k\), the three possible coefficients modulo 31 are \(1,16,5\), all split, and each whole conic has a valuation-one \(+9\) point. In a split 179 row, restricting the Pell exponent to multiples of 30 makes \(Z\equiv0\bmod31\) while preserving the entire \(89\cdot179\) part of the orbit at 179. Finally the \(+32\) gate makes \(t+25\equiv-7\bmod179\), so \(+25\) adds no restriction on the selected suborbit.

### Why there is one exceptional lift

For \(T=[46]Q\), its formal parameter \(w=-x'(T)/y'(T)\) is \(125\cdot179\bmod179^2\). Translation gives
\[
x'([r]Q+jT)\equiv x'([r]Q)+2y'([r]Q)wj\pmod{179^2}.
\]
This follows from the invariant differential, or by expanding the addition formula at the identity. Since \(w\) is divisible by 179, the first-order formula applies to every integer \(j\).

The \(+32\) roots are \(Z=\pm24\bmod179\), and all surviving points have \(Y\ne0\bmod179\). The replay computes their orders and verifies that the least order \(d\) divides all the others. Their unique prime-to-179 lifts have the same \(t\)-value by sign and inversion. When \(\lambda\) changes to \(\lambda+\Delta\) with \(179\mid\Delta\), the lift's second coordinate is multiplied by \(1-\Delta/(2\lambda)\bmod179^2\). Thus \((t+32)/179\bmod179\) on the prime-to-179 lifts is affine in \(j\), with nonzero slope in every row. This proves the single exceptional lift. If the unit order grows by 179, its orbit contains the full depth-two kernel. Moving through that kernel changes \(t+32\) through all lifts because both \(Y\) and \(t'(Z)\) are units. If the order stays prime to 179, the unique lift is the only one the orbit can use.

### Literal control and infinite scope

For \([190]P\), the exact radicand is positive, nonsquare, and 128445 bits. Here \(190=6+46\cdot4\) and \(\lambda_{190}\equiv24002\bmod179^2\). The whole-conic point \((Y,Z)=(15061,24)\bmod179^2\) gives \(t+32\equiv108\cdot179\). The prime-to-179 lifts instead give zero modulo \(179^2\). This chart meets the three named requirements **if and only if** its global Pell unit has order divisible by \(89\cdot179\) modulo \(179^2\).

The exceptional condition also occurs on infinitely many genuine charts with the automatic 31 shield. Take \(k\equiv8424\bmod172914\). This gives \(6\mid k\), \(k\equiv190\bmod(46\cdot179)\), and \(k\equiv3\bmod7\). The order-seven orbit of \(Q\bmod17\) gives \(\lambda_k\equiv3\bmod17\), a nonsquare. The positive real range of \(\lambda\) contains an open arc around \(Q\), and each progression of multiples of this nontorsion point is dense in its real identity component. Thus infinitely many such \(k\) give \(\lambda_k>0\). The square class of \(x([k]P)\) is trivial by the chord product rule since \(x(P)=25\). These are actual direct \(+4\) charts, with the stated necessary and sufficient unit-order condition. No claim is made for the full 47-gate panel.

At finite admitted rows, the elliptic x-coordinate is a unit at 179: if it had nonzero valuation, the displayed original formula for λ would have a pole because 1525 is a unit. Thus the integral chart scaling is a unit and the local torus screen applies. At r=0 the parameter has a pole with dominating nonsquare class −1, ruling out unit Z. The good-reduction orders 46 and 7 at 179 and 17 also certify that Q is nontorsion.

Run `python3 verify.py` for the entire table, exact [190]P, and the controls at 31 and 17. This is an exact local criterion in terms of the unknown global unit order, not an assertion that a global unit has that order.
