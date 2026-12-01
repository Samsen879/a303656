**Two global families of norm-preserving sextic representatives are excluded.** The obstruction covers every Gaussian parameter, including parameters with denominators, for both the constant family \(s=m\) and the affine line \(s=m(1+z)\). The first is excluded at 5 and the second at 17. The affine line nevertheless has a genuine two-ordinate control at both places above 5. **Literal \(C\) and global \(T\) remain UNKNOWN.**

### The families and their scalar class

Use \(z=X-t\), \(g(z)=G(t+z)\), \(H=-zgJ\), and the literal identity
\[
J=A\bar A+zB\bar B,\qquad A=U+iV,\quad B=W+iZ.
\]
For \(s\in\mathbb Q(i)[z]\), put
\[
N_s=A+sB,\qquad D_s=zB-\bar sA.
\]
At a sextic root \(\beta\), the defining identity gives
\[
D_s(\beta)\overline{D_s(\beta)}
=-\beta N_s(\beta)\overline{N_s(\beta)}.
\]
Thus \(\beta N_s(\beta)/D_s(\beta)\) has relative norm \(-\beta\), just as the original \(A(\beta)/B(\beta)\) does. Its sextic norm lies in the same Gaussian scalar coset. For the families tested here, the support degrees are at most \(3,3\) for constants and \(3,4\) on the affine line. The support evaluations at \(\beta\) are nonzero by sextic irreducibility.

The two supports are coprime for every finite \(m\) on either line. The replay checks \(A,B\) are coprime. A common zero would then satisfy \(z+s(z)\bar s(z)=0\). For constants this root is real. For \(s=m(1+z)\), the quadratic has discriminant \(1+4N_{\mathbb Q(i)/\mathbb Q}(m)>0\), so its roots are real as well. At a real common zero the defining identity would give \(J(z)=0\), contrary to its exact Sturm count.

### Whole-family ordinate obstruction

At a split prime \(p\), normalize a parameter \(m=k/\ell\) projectively at the place \(i\mapsto\iota\). The two supports to check are the numerator at that place and the denominator at its conjugate place. For the affine line, for example, their reductions are
\[
\ell A_+ + k(1+z)B_+,\qquad
\ell zB_- - k(1+z)A_-.
\]
Here \(+\) denotes \(i\mapsto \iota\), and \(-\) denotes \(i\mapsto-\iota\). The same projective pair appears in both tests. Thus exactly \(p+1\) parameter residues suffice, including \([1:0]\) for parameters with negative valuation.

The veto is a **simple irreducible factor** of either reduced support on which \(H\) is a nonzero nonsquare. Such a factor lifts to an unramified root field, even if the support loses leading degree modulo \(p\). Every lift of that residue fails the ordinate condition there.

For constants, all six residues at \(p=5,\ \iota=2\) are vetoed:

| Parameter residue | Support | Simple veto factor |
|---:|---|---|
| 0 | \(D_-\) | \(z+3\) |
| 1 | \(N_+\) | \(z^2+4z+1\) |
| 2 | \(N_+\) | \(z+3\) |
| 3 | \(N_+\) | \(z^2+4z+2\) |
| 4 | \(N_+\) | \(z^3+4z+2\) |
| \(\infty\) | \(N_+\) | \(z+2\) |

For \(s=m(1+z)\), the same test excludes **all 18 residues** at \(p=17,\ \iota=4\). These exclusions also apply to any signed divisor whose projection to the \(z\)-line agrees with the divisor of \(N_s/D_s\) modulo 2: over the nonsquare fibre the projected multiplicity of a rational divisor must be even, while the simple veto factor has odd multiplicity.

**Actual local control.** For \(s=2(1+z)\), both supports have square ordinates at **both** places above 5. On the \(+\) side, \(N_+\) has a square-ordinate quadratic reduction and one negative-valuation root, where the leading square class of \(H\) suffices. On the \(-\) side, the two near roots of \(D_-\) have depth 1, from the scaled reduction \(D_-(5w)/25\equiv2w^2+w+2\bmod5\). The scaled cluster polynomial reduces to \(2(w-1)^2\); both scaled roots are units, regardless of the ramification of their fields. There \(H/z^2\equiv1\bmod5\), hence is a square by Hensel lifting in either root field. The other roots pass by simple square reductions. At 17 this same numerator has the simple root \(z\equiv-1\) with \(H\equiv7\), a nonsquare. Thus the split-5 pass is an actual local lift, and the split-17 failure is exact.

For a general Gaussian affine parameter \(s=c+dz\), the split-5 simple-factor screen leaves only three projective residues at \(i\mapsto2\), namely \([1:1:1],[1:2:2],[1:3:3]\) in coordinates \([\ell:k_0:k_1]\). At \(i\mapsto-2\) it leaves four, \([1:1:1],[1:2:2],[1:2:4],[1:4:4]\). This is a necessary restriction on the broader family. Its global realizability remains open.

### Standalone replay

Run `python3 verify.py` (SymPy) or `gp -q verify.gp` (PARI/GP).
