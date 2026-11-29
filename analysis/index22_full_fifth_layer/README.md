**Exactly 264 mod-\(121\) parents of the frozen index-22 seed reach \(11^5\).** They produce **\(1{,}186{,}338{,}480{,}114{,}044{,}884\)** original-coordinate roots modulo \(11^5\). The certificate covers both components and both rank-two exceptional lines. It checks coefficients and solves affine systems without enumerating the fourth-layer roots.

### Fifth-layer transport

Put \(p=11\). Keep the unreduced integer sections from layer four. Write the free-coordinate vector as \(h_X+pz+p^2w+p^3v+p^4T\). The fourth-layer head rows are \(26,27\) at rank two and \(14,26,27\) at rank three. Their divided derivative is \(J\).

For every fourth-capable parent, the replay computes raw row multipliers satisfying
\[
F_i-p\,\lambda_i F_{\rm head}\equiv p^4c_i\pmod{p^5},
\qquad i=28,29,30,31.
\]
Here \(c_{29}=c_{30}=c_{31}=0\). At rank three \(c_{28}=0\). At rank two,
\[
c_{28}=-4t(t-t_*)^3,\qquad
t_*=8\ \text{on }v=0,\qquad t_*=6\ \text{on }u=0.
\]
Thus only \(t=0,t_*\) survive on each exceptional line. After the old head equations in \(w\) are solved, row 15 is a nonconstant affine equation at rank three and a unit times an affine square at rank two. On the square’s zero hyperplane, row 14 imposes one more affine condition at \(t=0\) and vanishes identically at \(t=t_*\).

| Surviving stratum | Mod-\(121\) parents | Free dimension of \(w\) | Mod-\(11^5\) roots per parent |
|---|---:|---:|---:|
| Rank three | 220 | 3 | \(p^{14}\) |
| Rank two, \(t=0\) | 22 | 3 | \(p^{15}\) |
| Rank two, \(t=t_*\) | 22 | 4 | \(p^{16}\) |

For each allowed \(w\), the \(v\) equations use the same rank-\(r\) matrix \(J\), giving \(p^{7-r}\) choices. The top digit \(T\) has \(p^7\) choices. The replay found \(60{,}877{,}922{,}204\) actual fourth-layer roots that extend. It checks matched original-coordinate positive and negative lifts above the same mod-\(121\) parents in all six component–stratum combinations.

The fifth-layer packets use 85 weighted Newton nodes per chart, with weights 1 for the two parent parameters and 2 for the seven components of \(w\). Terms of weight at least 5 vanish modulo \(p^5\) in the integral unit graph. The coefficient checks therefore cover all \(w\), including the quadratic terms used in the square reduction. [Frozen native catalog and evaluator](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)


### Replay

Run `python3 -B index22_full_fifth.py`. Classification is for the stated frozen evaluator and level five only.
