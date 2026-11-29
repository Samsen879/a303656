On a literal mod-\(121\) parent of frozen **catalog index 7**, no constant linear correction with a unit coefficient on original row 15 can make its derivative vanish modulo \(11^3\) across the parent. A quadratic correction in the normalized head does remove the quadratic term. Using that structure, I obtained exact counts through \(11^6\):

| Modulus | Original-coordinate roots in this parent |
|---|---:|
| \(11^3\) | \(11^5=161051\) |
| \(11^4\) | \(11^9=2357947691\) |
| \(11^5\) | \(11^{12}=3138428376721\) |
| \(11^6\) | \(2\cdot11^{14}=759499667166482\) |

The parent uses the frozen gauge \(x_1=1\) and has original coordinates
```text
(77,1,81,116,1,38,33,0,104,41,96,20,96,70,11,0,
 113,106,23,109,98,53,99,0,82,35,43,119,28,113,0,0)
```
The replay constructs genuine sixth roots in both surviving classes and a genuine fifth root in the same parent whose row-28 carry excludes every sixth child. The count is specific to this parent. [Frozen evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)

### Correction and exact counts

Set \(p=11\). The rank-27 regular graph has free coordinates \(27,\ldots,31\) and residual original rows \(14,15,28,29,30,31\), with zero-based numbering. Write \(h=h_0+p^2t\) in these five free coordinates. The following are coefficient identities over \(\mathbb F_{11}\):
\[
 G=\frac{R_{14}}{p^3}=2+\ell t,\qquad
 H=\frac{R_{15}}{p^4}=10+a t+7(\ell t)^2,
 \qquad
 \ell=(2,2,3,6,1),\quad a=(3,1,8,9,10).
\]
The other four residuals vanish modulo \(p^5\) on the whole fixed parent. The replay checks these formulas on a 21-node quadratic lower set. Integral Taylor expansion makes terms of degree at least three invisible modulo \(p^6\).

The constant-correction test fails already between \(h_0\) and \(h_0+p^2e_0\). The change of \(D_hR_{15}/p^2\bmod p\) is \((1,1,7,3,6)\). A constant correction involving \(R_{14}\) must use a coefficient divisible by \(p\), since \(D_hR_{14}/p\bmod p=\ell\) and the other rows have derivatives divisible by \(p^2\). Such a correction contributes zero to the derivative difference modulo \(p^3\). Rows 28–31 also contribute zero. Thus the row-15 difference persists for any unit coefficient on row 15.

The reusable quadratic criterion is exact at coefficient level. For an affine head \(G=c+\ell t\) and a quadratic carry \(H\), subtracting a polynomial in \(G\) of degree at most two can make \(H\) affine precisely when its quadratic part is a scalar multiple of \((\ell t)^2\). Here \(H-7G^2=4+(2,0,1,6,4)t\). On \(G=0\), the remaining carry is \(5+a t\), whose slope is independent of \(\ell\).

At layer four, \(G=0\) leaves four \(t\)-digits. At layer five, \(G=H=0\) leaves three \(t\)-digits, the next head equation leaves four digits, and the top digit contributes five. At layer six, put \(w=t_4\). On the affine section \(G=H=0\), ten quadratic nodes certify
\[
(R_{28},R_{29},R_{30},R_{31})/p^5=(4w(w+2),0,0,0)\pmod p.
\]
These rows are independent of increments divisible by \(p^3\) at precision \(p^6\), since their derivatives on the parent are divisible by \(p^3\). The two roots \(w=0,9\) leave two other \(t\)-digits. The weight-three digit solves two affine equations with independent slopes \(\ell\) and \(a+14(\ell t)\ell\), leaving three digits. The weight-four head leaves four digits, and the top contributes five. This gives \(2p^{2+3+4+5}\).

### Pinned inline replay

Save as `index7_parent.py` and run `python3 -B index7_parent.py FROZEN_DIRECTORY` with the two files from the linked commit. The evaluator loads in an isolated namespace. The replay prints the full original-coordinate controls.

This is a coefficient-method comparison on an early parent of the same index-7 seed; [#439](https://github.com/Samsen879/a303656/pull/439) already closed the seed at a higher precision. No reopening or new global lift claim.
