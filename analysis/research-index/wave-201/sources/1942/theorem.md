**Both missing rows are impossible throughout 30 new \(D=13\) minus-divisor shelves, for every actual plus divisor at ordinary height.** All 30 shelves lie outside the previous signed-block shelf and its involution. Two of them contain verified ordinary-height targets with both integer norm coordinates, both heads, all six inert checks, and physical row \(29\). The accepted five-row target remains verified. Fixed \(\Xi\) is separate, and no sixth row was found.

### Transfer across shelves

Write the minus divisor as \(a=z3^k\), with \(3\nmid z\) and \(z\mid A\). In this transfer \(z\) is a unit at both missing primes \(p=956353,5301533\). Since \(v_p(A)=1\) and \(S=-1\bmod p\), the minus contribution is
\[
\ell_p(z,k)=169z^2\,9^k\bmod p.
\]
For arbitrary unit plus residues, the two possible row signs \(U=+1,-1\bmod p\) are available precisely when \(\chi_p(52-\ell_p)\ge0\) and \(\chi_p(-52-\ell_p)\ge0\), respectively. This follows by writing the plus contribution as \(x^2+y^2\) with \(xy=13S\), and checking the two squares \((x+y)^2,(x-y)^2\). When both signs fail, every actual plus divisor fails the row already at base depth.

Let \(t_p=\operatorname{ord}_p(9)\), which is \(34,38\) respectively. A unit factor move \(z\mapsto z\rho\) transfers the whole signed row profile whenever
\[
\rho^{2t_p}=1\bmod p.
\]
Indeed, there is then a unique \(\delta_p\bmod t_p\) with \(\rho^2=9^{\delta_p}\), and the new profile at \(k\) is the old one at \(k+\delta_p\). These shifts add when disjoint factor moves are composed. This tests the actual **common** \(k\) against both shifted profiles.

The signed shifts admit a common translation modulo \(646\) exactly when their parities agree. For the obstruction to *both signs*, each clock can be halved. Multiplying \(\ell_p\) by \(-1\) exchanges the signs, and \(9^{t_p/2}=-1\). The two obstruction clocks are therefore \(17\) and \(19\), and always combine modulo \(323\). On the accepted skeleton, the blocked residues are
\[
\{0,1,2,15\}\bmod17,\qquad
\{0,3,9,12,13,14,16,17,18\}\bmod19.
\]
Exactly **36** phases per 323 block both rows. The signed distinction is real. On one actual moved skeleton, depths \(544\) and \(867\) give only the negative and only the positive sign, respectively, at \(5301533\). The latter depth is outside the real height projection.

### Literal shelves and controls

The replay obtains one two-block move and eight four-block moves by inverse-signature joins on a coprime refinement of the actual factors of \(A\). Their disjoint unions give 216 distinct skeletons. For each skeleton, the exact ordinary-height projection on \(a\) leaves at most two consecutive depths of 3. Of the 216 skeletons, 89 have no projected depth, **30 block both rows at every projected depth**, and 97 remain open to at least one missing row in the local test. Those 97 are local outcomes only.

Two literal controls from the 30 blocked shelves are:

| Move indices | Minus depth | Plus address | \(U\bmod 2^{32}\) | Physical rows |
|---|---:|---:|---:|---|
| \(0,2,5\) | 2856 | 3765296774 | 3449986203 | 29 |
| \(0,2,4,6,8\) | 13600 | 5125732812 | 2819364507 | 29 |

The obstruction covers every plus divisor at either minus depth. The selected plus addresses independently verify that these shelves contain genuine ordinary-height targets.

### Standalone replay

Run `python3 -I -B check.py`. Exact controls pass, independent proof audit pending. Depends on the character test from #1922 and complements #1937.
