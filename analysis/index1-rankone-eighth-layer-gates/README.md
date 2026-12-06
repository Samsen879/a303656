# Eighth-layer exact gates in the native index-1 rank-one family

**Exactly 22 of the 33 seventh-capable rank-one heads reach \(11^8\).** Every \(s\) survives at \(X=3\) and \(X=8\). At \(X=10\), original row 30 excludes the entire linear branch. The exact total in these heads is
\[
133\cdot11^{18}=739\,469\,002\,694\,466\,786\,973
\]
original-coordinate roots modulo \(11^8\).

### Eighth-layer gates

The scope is frozen catalog index 1, twist \(1\), gauge \(x_2=1\), with the previous unreduced section \(h=h_2+11\tau(X,s)+11^2v\). In particular, the \(K\)-coefficient in \(\tau\) remains \(10X+28\). Set \(p=11\), and use zero-based original rows. The new joint packet uses **396 weighted Newton nodes** and agrees coefficientwise with the seventh-layer packet modulo \(p^7\).

Write \(v=v_0+pw+p^2z+\cdots\). At fixed \((X,s)\), the predecessor fixes the surviving first-digit \(q\). The remaining first-digit coordinates are \((r,j)\), with the literal substitution \(n=q+10r\). At the next digit, use \(T=N+6W\), \(R=10T+K+6W\), and \(E\) for the tangent directions. Write their coefficients as \((k,l,m)\). The section in the table includes the required row-14 and row-15 corrections before the tail is divided.

| Stratum | Eighth-layer gate | Roots per literal mod-\(121\) head |
|---|---|---:|
| \(X=3\), double | Row 28 gives \(9k^2+B_s(r,j)k+C_s(r,j)=0\). Rows 29–31 vanish. | \(21p^{18}\) for \(s=1,6\); \(10p^{18}\) otherwise |
| \(X=8\), simple, \(d=6\) | Row 29 gives \(c_s-4r=0\). Row 28 then fixes one \(z\)-digit with slope \(6\). | \(p^{17}\) |
| \(X=10\), linear | Row 30 divided by \(p^7\) is the constant \(8\). | \(0\) |

The double-branch discriminant is independent of \(j,l,m\). It has the form \(4r^2+b_sr+c_s\), with the following coefficients in order \(s=0,\ldots,10\):
```text
(b_s,c_s) = (2,2) (2,3) (0,8) (7,2) (1,10) (4,9)
            (5,5) (4,0) (1,3) (7,8) (0,5)
```
The resulting numbers of \((r,k)\) pairs are `10 21 10 10 10 10 21 10 10 10 10`. Each pair contributes \(p^{18}\), including the free \(j,l,m\), the remaining head-compatible digits, and the top digits. At \(X=8\), the row-29 equation fixes \(r\) uniquely, leaving \(j\) free. The row-28 equation fixes one of the three head-compatible \(z\)-digits. This gives \(p^{17}\) per head.

The degree bound comes from retaining the divided coefficient polynomials before solving the two head pivots. At fixed \((X,s,q)\), the corrections in \(w\) have degree at most two in the lower free digits. The replay verifies the needed constancy of the ambient row-15 normal derivative. The normal and tangent corrections in \(z\) have degrees at most three and four. Substituting these into the divided row-28 expansion gives degree at most five for the double-branch gate. The discriminant then has degree at most eight. Integer polynomial lifts of the corrections can be used for these bounds. Changing their representatives by multiples of \(p\) is absorbed at the next pivot, and the free \(z\)-directions have row-28 slope zero on the double branch.

For \(X=8\), the additional seventh-layer \(T\)-correction has degree at most three, so the next row-29 carry has degree at most five in \((r,j)\). Its derivatives in the two free \(w\)-directions \(R,E\) vanish by the preceding row-29 identity on the fixed-\(q\) locus. Row 30 is divisible by \(p^7\) coefficientwise, so its carry only needs the first-digit cubic packet. These bounds certify the table without enumerating top digits.

### Original controls and replay

The replay checks genuine eighth-layer roots with free coordinates `(473642,15893603,921,33,465729)` at \(X=3,s=0\) and `(2206912,15258441,2439,33,2066801)` at \(X=8,s=0\). It also verifies full 33-row lift failures for seventh-layer roots in the same two heads, and for an \(X=10\) root with row-30 carry \(8\).

Run `python3 -B verify.py rankone7.py rankone56.py seed.py FROZEN_DIR` with the [#605 pinned predecessor](https://github.com/Samsen879/a303656/blob/e1e6c5eb092445cda4667af9faf2802726267bf3/analysis/index1-rankone-seventh-layer-quotient/verify.py) and the two pinned inputs linked there. I ran the incremental check against the local frozen files. The predecessor verifies the evaluator and catalog digests. [Pinned source files](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
