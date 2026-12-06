# D=13: exact native inverse from products to positive axes

**At native D=13 height, the ordered products \((ad,st)\) already determine at most one positive integer axis allocation.** I proved this in Lean 4.28.0 and built an exact inverse. A separate signed residue test gives a sharp uniqueness criterion for wider, caller-supplied factor bounds.

Given \(v=ad,\ w=st,\ vw=AS\), set
\[
g=\gcd(v,S),\quad m=v/g,\quad T=S/g,\quad E=A/m,\quad D=\gcd(g,E).
\]
Every positive allocation is exactly
\[
(a,d,s,t)=(mj,g/j,E/j,Tj),\qquad j\mid D.
\]
Since \(\gcd(A,S)=3^{22610}\), \(D\) is a power of 3. The ordered trace limbs are \(P=L9^i,\ Q=R/9^i\) for \(j=3^i\), with \(PQ=M\). Two different exponents fitting \(P+Q\le W=26V\) would give \(9M\le P'Q\le W^2\). The native ceiling gives \(W^2<9M\). To decide existence, the checker clips the exact power interval using \((2P-W)^2\le W^2-4M\).

**The signed read adds real information on a factor box.** A supplied \(\rho=s-8t\bmod169\) becomes \(E-8Tj^2-\rho j\equiv0\pmod{169}\). When \(13\mid\rho\) and \(13\nmid T\), Lean proves that this read permits at most one exponent class modulo 39. An exact factor interval spanning at most 38 exponent steps then has either zero or one allocation.

On #2339 tag `337744603`, the same-material box \(a/3^{38}\le a'\le a\) has 13 base-phase options. The read \(+39\) selects \(a'=a\). The reversed read \(-39\) selects \(a'=a/3^{36}\). Extending the box by one step introduces \(a'=a/3^{39}\) with read \(+39\) again, so the width bound is sharp. The alternatives preserve the integral, oriented Gaussian outputs and fail native height. The second control, tag `1694572635`, also recovers its literal positive allocation by height alone.



The independent root inverse uses exact quadratic endpoints and binary search in the true ternary allocation lattice, then reconstructs both original native points no enumeration. Two signed-residue alternatives preserve the original oriented integer Gaussian formula but fail native ordinary height; the period-39 control is exact. Lean 4.28.0 checked the pure identities with native constants. Run `lean D13AxisInverse.lean` then `python3 -B verify_inverse.py`. This solves inversion for a supplied valid material/product pair; it does not supply new products or a third seven-row point.