# Original seventh-layer controls in the native index-1 rank-one family

**Exactly 33 of the 55 sixth-capable rank-one heads reach \(11^7\).** All eleven \(s\)-values survive at \(X=3,8,10\). Original row 29 excludes both simple branches at \(X=4,5\) and exactly one of the two simple branches at \(X=8\). The total in the specified family is
\[
11^{18}+2\cdot11^{17}=6\,570\,811\,370\,490\,819\,023
\]
original-coordinate roots modulo \(11^7\).

### Seventh-layer classification

The scope is catalog index 1, twist \(1\), gauge \(x_2=1\), with the same unreduced section \(h=h_2+11\tau(X,s)+11^2v\) from the preceding replay. In particular, \(\tau\) uses \(10X+28\) as its \(K\)-coefficient. Set \(p=11\). For the previous sixth-layer row-28 quadratic \(P_{X,s}(q)=Aq^2+Bq+C\), let \(d=P'_{X,s}(q)\) at a root.

| \(X\) | Sixth-layer branch | Original row-29 carry \(F_{29}/p^6\bmod p\) | Seventh-layer roots per head |
|---|---|---:|---:|
| 3 | Double | \(0\) | \(p^{17}\) |
| 4 | Two simple | \(5\) on both | \(0\) |
| 5 | Two simple | \(5d+4\) on \(d=5,6\) | \(0\) |
| 8 | Two simple | \(d-6\) on \(d=5,6\) | \(p^{16}\), all from \(d=6\) |
| 10 | Linear | \(0\) | \(p^{16}\) |

These identities hold for every \(s\) and every free digit in the corresponding sixth-layer branch.

### How the carries transfer

The unit graph gives the six original residual rows \(14,15,28,29,30,31\). Its packet modulo \(p^7\) has weighted support at most six in \((X,s,v)\), with weights \((1,1,2,2,2,2,2)\). The **228 weighted Newton nodes** recover the packet and reproduce its entire reduction modulo \(p^6\). Rows 30 and 31 vanish modulo \(p^7\). Row 29 is divisible by \(p^6\) coefficientwise, so its seventh-layer carry depends only on the first \(v\)-digit. At fixed \((X,s,q)\), its restriction has degree at most three in the two free first-digit coordinates \((r,j)\). Ten nodes verify each entry in the table.

For row 28, write the next \(v\)-digit as \(w\). The row-14 normal and row-15 tangent corrections leave a three-dimensional affine space of \(w\)-choices. On this space, the row-28 carry varies with slope \(d\) in the free \(q\)-direction. This follows by differentiating the previously verified \(P_{X,s}\) along that direction. Thus the simple survivor at \(X=8\) and the linear survivor at \(X=10\) each impose one further scalar equation on \(w\).

At \(X=3\), every such slope is zero, so the true constant carry matters. Take the section of \(w\) obtained by correcting row 14 along \(e_y\) and row 15 along \(W\). After those corrections the row-28 carry is a polynomial of degree at most four in \((r,j)\). The normal correction has degree at most two, the tangent correction has degree at most three, and the derivative of the divided row-28 quadratic is affine. **Fifteen nodes for each \(s\)** verify zero on this entire double branch.

Per surviving \(q\), the unrestricted weights are \(p^2\) for the first \(v\)-digit, \(p^2\) for \(w\) in a simple or linear branch and \(p^3\) in the double branch, then \(p^3,p^4,p^5\) for the remaining digits. These give the counts in the table without enumerating any top digits.

### Native controls and replay

At the same literal head \((X,s)=(8,0)\), the \(q=5\) branch gives a full seventh-layer root with free coordinates `(128011,639342,1229,33,122210)`. The \(q=10\) branch gives a genuine sixth-layer root with row-29 carry \(10\) and an inconsistent full 33-row next-digit system. The replay also constructs full seventh-layer roots in the double and linear branches.

Run `python3 -B verify.py rankone56.py seed.py FROZEN_DIR` with the pinned [#602 rank-one replay](https://github.com/Samsen879/a303656/blob/92faa82e652fb83963cb659ebe69690c3832945f/analysis/index1-rankone-sixth-discriminant/verify.py) and [#598 seed replay](https://github.com/Samsen879/a303656/blob/cf0b37b53a13c7f554930a5a4a560799471bd1f4/analysis/index1-full-seed-lower-layers/verify.py). The predecessor verifies the frozen evaluator and catalog digests. I ran this incremental check against the local frozen files. [Pinned source files](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
