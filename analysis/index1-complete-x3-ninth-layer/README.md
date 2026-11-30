# Complete exact ninth-layer map on the native index-1 X=3 family

**The \(X=3\) ninth-layer classification is complete.** Exactly six of the eleven literal mod-\(121\) heads reach \(11^9\). There are seven surviving nonzero-derivative subfibres and four surviving zero-derivative subfibres. Each contributes \(11^{20}\) roots, for a total of
\[
\boxed{11^{21}=7\,400\,249\,944\,258\,160\,101\,211}.
\]

This is the frozen index-1, twist-one, \(x_2=1\) rank-one chart, with the same unreduced \(10X+28\) section and \(X=3\) fixed.

### Exact carry and survivor rule

Set \(p=11\). Use the previous first-digit coordinates \((r,j)\), and the next tangent digit \(kT+lR+mE\). Let \(B_s(r,j)\) be the linear coefficient of the eighth-layer quadratic \(9k^2+B_s(r,j)k+C_s(r,j)\) and set \(y=18k+B_s(r,j)\). Thus the eighth-layer condition is \(y^2=D_s(r)\).

The ninth-layer original rows \(29,30,31\), after the earlier head pivots and division by \(p^8\), are
\[
\bigl(G_s(r,y),0,0\bigr)
\]
on that eighth-layer locus. The polynomials are
\[
D_s(r)=4r^2+d_sr+e_s,\qquad
G_s(r,y)=-r^2+(r+\alpha_s)y+\beta_sr+\gamma_s.
\]

| \(s\) | \((d_s,e_s)\) | \((\alpha_s,\beta_s,\gamma_s)\) | Surviving \((r,y)\) |
|---:|---:|---:|---|
| 0 | \((2,2)\) | \((3,-2,-3)\) | \((2,0),(6,2)\) |
| 1 | \((2,3)\) | \((3,0,1)\) | — |
| 2 | \((0,8)\) | \((0,-3,2)\) | — |
| 3 | \((7,2)\) | \((5,0,5)\) | — |
| 4 | \((1,10)\) | \((-4,-2,5)\) | — |
| 5 | \((4,9)\) | \((-5,2,-2)\) | \((4,1)\) |
| 6 | \((5,5)\) | \((2,1,3)\) | \((0,4),(2,8),(8,2)\) |
| 7 | \((4,0)\) | \((-5,-5,-4)\) | \((10,0)\) |
| 8 | \((1,3)\) | \((-4,-5,-2)\) | \((0,5),(5,8)\) |
| 9 | \((7,8)\) | \((5,1,-2)\) | \((5,0),(7,0)\) |
| 10 | \((0,5)\) | \((0,2,-3)\) | — |

For \(y\ne0\), the original row-28 carry fixes one tangent digit at the next scale, with slope \(y\) after the head corrections. At \(y=0\), that slope vanishes. The actual row-28 carries in the four cases are
\[
\begin{array}{c|c}
(s,r)&F_{28}/p^8\bmod p\\ \hline
(0,2)&1+j+5l\\
(7,10)&9-3j+5l\\
(9,5)&6-2j-l\\
(9,7)&7+2j+l .
\end{array}
\]
All four fix \(l\) uniquely. The digit weights are \(p,p^2,p^2,p^3,p^3,p^4,p^5\) in the nonzero-derivative case and \(p,p,p^3,p^3,p^3,p^4,p^5\) in the zero-derivative case.

### Coefficient certificate

Fixing \(X=3\) reduces the ninth-layer original graph to **294 weighted Newton nodes**, with weights \(1,2,2,2,2,2\) in \((s,v)\). The raw values agree with the eighth-layer packet at those nodes. After the head corrections, the stronger identity for row 29, before imposing the eighth-layer quadratic, is
\[
F_{29}/p^8\equiv G_s(r,y)-(2+2s)\bigl(y^2-D_s(r)\bigr)\pmod p.
\]
Here \(B_s(r,j)\) is affine, so \(k=(y-B_s(r,j))/18\) can be taken as a literal affine section for the coefficient check. For fixed \(s\), the corrections at the first two higher digits have degrees at most two and four. Since \(F_{29}/p^6\) has a leading cubic, its next divided carry has degree at most six in \((r,j,y,l,m)\). The verifier checks the stronger identity on that lower set. Free \(z\)-shifts have zero row-29 slope in all three tangent directions. Rows 30 and 31 are unchanged by those shifts at this precision.

For the zero-derivative calculation, fix \((s,r,j,k)\). The \(w\)-section is affine in \(l,m\); its next two head sections have degrees at most two and three. Thus the divided row-28 carry has degree at most three in \(l,m\). Ten nodes certify each displayed affine formula for each \(j\). Free higher tangent shifts cannot change this carry at \(y=0\), since its slope is the derivative of the eighth-layer quadratic on the head-solved graph. This accounts for the zero-derivative fibres without assigning them the simple-root lift rule.

### Replay and native controls

Run `python3 -B verify.py rankone8.py rankone7.py rankone56.py seed.py FROZEN_DIR`, taking [#608's pinned eighth-layer replay](https://github.com/Samsen879/a303656/blob/ce95db3d5322b34661c684e9add21b56938da812/analysis/index1-rankone-eighth-layer-gates/verify.py) and its dependencies. The code prints full coordinates for a zero-derivative ninth-layer root, its matched eighth-layer root with row-28 carry \(1\), and a new simple ninth-layer root at \(s=5\). I ran the incremental replay against the frozen local files. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
