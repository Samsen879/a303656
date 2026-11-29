I verified **all 22 ninth-capable rank-two parents** of frozen catalog index 22 at layer ten. This includes the ten additional \(u=0,\ t_{\rm parent}=6\) parents and the ten additional \(v=0,\ t_{\rm parent}=8\) parents, with \(s=1,\ldots,10\) on each line. Both previously verified \(s=0\) parents were recomputed.

| Scope | Original roots mod \(11^{10}\) | Ninth roots that extend |
|---|---:|---:|
| Each literal mod-121 parent | \(12\cdot11^{30}\) | \(12\cdot11^{23}\) |
| Each eleven-parent line | \(132\cdot11^{30}\) | \(132\cdot11^{23}\) |
| Both lines | \(264\cdot11^{30}=4606642198986011532099524191003464\) | \(264\cdot11^{23}=236393584219382666273084184\) |

Each extendible ninth root has exactly \(11^7\) children. The 14 ninth-capable rank-three parents remain undecided at layer ten. These are finite congruence counts in the frozen gauge.

### What made the batch work

Write \(p=11\) and use \((e,T)\) for the centered conic coordinates. In the raw ninth chart \((x,y_1,y_2)\), most parents have \(e=x+\lambda y_2\) with \(\lambda\ne0\). I kept \(x=X\) canonical and used the literal integer section \(y_2=\widetilde{\lambda^{-1}}(e-X)\), with the inverse lifted to \([-5,5]\). This retains the signed section without introducing a carry from \(x\). At \(u=0,s=8\) and \(v=0,s=3\), the section instead fixes \(y_2=e\). On the two \(u=0,s=8\) branches where the old pivot search picked \(x\) first, row 14 also has a constant unit slope in \(y_1\), so \(x\) can still be kept canonical.

The two raw \(p\)-step translations of \(y_1,y_2\) give the same centered weight-four vectors at every parent:
\[
(0,9,5,1,0),\qquad (0,3,6,0,1).
\]
The triangular free-coordinate section proves these translations globally modulo \(p^5\). Its weight-three dependence on \(y_1,y_2\) is linear, and a \(p\)-step leaves its weight-four polynomial unchanged modulo \(p\). Both vectors preserve \(T\).

On a branch that solves row 14 in \(y_1\), the replay checks that the radical part \(M=(9,5,1,0)\) of the \(y_1\)-translation annihilates the row-14 Hessian and every radical linear coefficient. The section computes the same **integer** \(y_1\) for all representatives of a radical class modulo \(M\). To see injectivity, equality of physical residues through weight four first fixes \(X\) and \(e\), then fixes the literal \(y_2\) and the radical class modulo \(M\). This fixes the integer \(y_1\) and hence the last radical digit. On the other branches, \(y_1\) is canonical and row 14 is solved along a constant radical direction. The replay finds that direction from the Hessian kernel and the nonconstant slopes. In particular, two branches at \(v=0,s=9\) require the **second** radical coordinate. Both constructions give \(p^5\) distinct lower labels per conic branch. The later free digits recover the pinned \(12p^{27}\) ninth roots per parent, so the sections cover the physical ninth roots.

The weighted support propagation uses the actual integer sections before interpolation. Adding exponent sets with the corresponding \(p\)-weights gives 122 head nodes and 217 tenth-residual nodes when solving in \(y_1\), and 76 and 146 when solving along a radical direction. Each coordinate index is below 11, so the Newton differences certify coefficients. There are 242 branches of the first type and 22 of the second.

### The coefficient certificate

After solving original head rows 26 and 27, the only remaining tenth carries are original rows 14 and 15, with zero-based numbering. They are affine in the five weight-five digits \(J\). Let their slopes be \(a\) and \(b\), respectively. The replay checks, on **every branch**, that \(b\) is constant, every nonconstant Newton coefficient of \(a\) belongs to \(\langle b\rangle\), and the constant coefficient of \(a\) has nonzero image modulo \(\langle b\rangle\). Thus a single invertible two-column minor works throughout each branch.

The first two columns fail on exactly 22 branches, all on \(v=0\). For example, at \(v=0,s=0,(e,T)=(1,5)\), \(b=(3,7,2,3,0)\) and the four constant minors \(a_0b_j-a_jb_0\), \(j=1,\ldots,4\), are \((0,9,10,1)\). The first minor vanishes identically, while columns 0 and 2 suffice.

For each conic branch, the count is \(p^5\) lower labels, \(p^3\) choices of \(J\), \(p^{10}\) choices at weights six and seven, \(p^5\) in the final head kernel, and \(p^7\) top digits. The original evaluator also checks matched controls at every parent. For example, the first controls at the new \(u=0,\ s=2,3,4,9,10\) parents reject genuine ninth roots with row-15 carries \(1,3,3,9,1\), respectively. Each shares its positive control’s mod-\(p^5\) prefix and has zero ambient row-15 Jacobian, so the nonzero carry excludes every tenth child.



## Pinned replay

Save the [ninth-layer replay](https://raw.githubusercontent.com/Samsen879/a303656/fe8074cb631fea86998b7641194d148fac21b6ed/analysis/index22_ranktwo_ninth/index22_ranktwo_ninth.py) as `round9.py`, then run `python3 -B batch10.py round9.py`. This classifies all 22 ninth-capable rank-two parents, not the 14 rank-three parents or the full tenth layer.
