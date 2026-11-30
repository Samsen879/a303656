# Genuine ninth-layer rank-one controls and full X8 classification

**The \(X=8\) family is classified through \(11^9\). Only \(s=9\) survives, with exactly \(11^{18}\) ninth-layer roots.** For \(X=3\), I classified two complete matched subfibres at \((s,r)=(0,6)\). The subfibre with eighth-gate derivative \(y=2\) has exactly \(11^{20}\) ninth-layer roots. The subfibre with \(y=9\) has none. I checked a full 32-coordinate ninth-layer root in both surviving cases.

### Original-row carries

The scope is frozen catalog index 1, twist \(1\), gauge \(x_2=1\), and the previous unreduced rank-one chart, including its \(10X+28\) coefficient. Set \(p=11\). Use the previous eighth-layer coordinates
\[
v=v_0+pw+p^2z+\cdots,\qquad
v_0=v_0(X,s,q,r,j),\qquad
w=w_{\rm section}+kT+lR+mE.
\]
At \(X=8\), the seventh-layer gate has already fixed the \(T\)-coordinate of \(w\), so only \(l,m\) are free. At \(X=3\), \(k\) is fixed by the eighth-layer quadratic, and \(y\) denotes that quadratic's derivative at \(k\).

| Scope | Ninth-layer original carry after the earlier pivots | Result |
|---|---|---:|
| \(X=8,\ s\ne9\) | \(F_{30}/p^8=8+4s\ne0\) | \(0\) |
| \(X=8,\ s=9\) | \(F_{29}/p^8=c(j)-4l\), and rows 30–31 vanish | \(p^{18}\) |
| \(X=3,\ s=0,\ r=6,\ y=2\) | Rows 29–31 vanish. Row 28 has slope \(2\) in the corrected next \(T\)-digit. | \(p^{20}\) |
| \(X=3,\ s=0,\ r=6,\ y=9\) | \(F_{29}/p^8=8\) | \(0\) |

The **690 weighted Newton nodes** recover the original graph packet modulo \(p^9\), with exact coefficient agreement modulo \(p^8\) with the predecessor. Rows 29, 30, and 31 are coefficientwise divisible by \(p^6,p^7,p^8\), respectively. For fixed literal lower digits \((X,s,r,j,k)\), the \(w\)-section is affine in \(l,m\). The \(z\)-head corrections are at most quadratic in \(l,m\), as is the \(X=8\) correction to row 28. Consequently, the row-30 carry is affine and the row-29 carry is at most quadratic in \(l,m\). The replay checks three and six nodes, respectively, for each relevant \(j\). Row 31 depends only on the first \(v\)-digit.

For row 29, free \(z\)-shifts along \(R,E\) have zero slope by the previous row-29 identity on the fixed-\(q\) locus. In the two \(X=3\) subfibres the replay also verifies zero \(T\)-slope. Thus the row-29 identities apply to every higher-digit choice. For row 28, solving the two head pivots gives an integral implicit section in the tangent variables. On that section, the derivative of the preceding divided gate controls the next carry. This gives slope \(6\) for the \(p^3T\) correction in \(v\) at \(X=8\), and slope \(y=2\) for the \(p^2T\) correction at the specified \(X=3\) survivor. The code also checks the latter slope with the original head corrections applied.

At \(X=8,s=9\), the weights by successive \(v\)-digits are \(p,p,p^2,p^2,p^3,p^4,p^5\), giving \(p^{18}\). For the \(X=3,y=2\) subfibre they are \(p,p^2,p^2,p^3,p^3,p^4,p^5\), giving \(p^{20}\). These counts require no enumeration of top digits.

### Original controls and replay

The two ninth-layer roots have free coordinates `(10530711,80206555,4859,132,10302666)` at \(X=8\), and `(4730664,160820627,1405,33,4643738)` at \(X=3\). In both heads the replay also constructs a genuine eighth-layer root with row-29 carry \(8\) and an inconsistent full 33-row next-digit system.

Run `python3 -B verify.py rankone8.py rankone7.py rankone56.py seed.py FROZEN_DIR` using the [#608 pinned predecessor](https://github.com/Samsen879/a303656/blob/ce95db3d5322b34661c684e9add21b56938da812/analysis/index1-rankone-eighth-layer-gates/verify.py) and its prior scripts. The earlier inline replays verify the frozen evaluator and catalog digests. I ran the incremental replay against those local files. [Pinned source files](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)

The `gate` name in the incremental check aliases the actual `tail` function from the pinned eighth-layer predecessor. The X=3 proof concerns only the two named subfibres.
