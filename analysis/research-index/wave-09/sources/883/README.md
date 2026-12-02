I found a limitation of the proposed bypass. **The two cofactors can simultaneously pass the original six finite reads and the real middle-height brackets in the common-phase relaxation.** They can also simultaneously fail exact depth one in that same relaxation. Both outcomes persist after prescribing any low residue of the numerator modulo a modulus at most \(5^\nu\). Thus an argument based only on those reads and a coarse interval for the power ratio cannot veto either native candidate. The actual power ratio remains unevaluated.

### A common-phase obstruction

Put \(g=5^\nu\), \(N=3^K(3^U-1)\), and \(D_r=5^{32}+Gr^2\). The two leading slope centers are
\[
\alpha_r u,\qquad \alpha_r=\frac r{D_r},\qquad u=\frac Ng .
\]
The previous one-sided error bound puts the exact centers within \(10^{-4}\) of these leading centers at the actual \(u\). In this section I let \(u\) vary and test which constraints can determine its phase.

The replay verifies one complete native finite cell \((s,k)\) for each cofactor, using the literal quotient in the marked rings. It includes the extra divisibility at \(23\) for \(r=46\), at \(13\) for \(r=104\), and the phase \(s=2\bmod25\). The slope representatives are
\[
s_{46}\equiv121382338912002\pmod{1028396909318400},
\qquad
s_{104}\equiv1527328729269252\pmod{2325071273241600},
\]
where the replay computes the cell moduli directly. Equivalently, both displayed representatives may be fixed modulo the common multiple
\[
M=53476639284556800 .
\]
For these slope classes the corresponding finite \(k\)-classes can be held fixed, and \(k\equiv1875\bmod3125\) can be appended by CRT. This stage leaves the full depth-one pole lift open.

The ratio of the two center coefficients is
\[
\frac{\alpha_{104}}{\alpha_{46}}
=\frac ba
=\frac{1741151547626792079023284}{1734748499212023644439191}
\quad\text{in lowest terms.}
\]
In fact, **any prescribed pair of slope classes modulo \(M\)** can simultaneously attain residuals in \((0.61,0.63)\) from their leading centers. Fix the first residual to \(31/50\) by taking
\[
u=\frac{s_{46}+jM-31/50}{\alpha_{46}}.
\]
As \(j\) runs modulo \(a\), the second center modulo \(M\) visits a translated grid of spacing \(M/a\). A point within \(M/(2a)<0.005\) of the desired second center suffices. This is an exact rational construction.

The residual interval lies strictly inside an ordinary middle-height bracket for both cofactors. In the small-\(k\) analysis, \(75<(p+V_0)/g<77\), \(28<|V_0|/g<31\), and the errors in the two norm coordinates are less than \(g\). Hence even the wider residual interval \([3/5,16/25]\) gives
\[
\tfrac12(4900) < (75\cdot3/5-1)^2+27^2,\qquad
(77\cdot16/25+1)^2+32^2 < \tfrac34(4800).
\]
Together with \(4800<R^2/g^2<4900\), these put the relaxed norm strictly between \(R^2/2\) and \(3R^2/4\).

Taking the two verified slope classes gives a simultaneous pass of that bracket and all six finite reads. Taking both slope classes to be \(0\bmod M\) gives the same strict real bracket and fails depth one at both slopes. These are controls for the relaxation. They do not replace the actual numerator or give integer targets.

### What a native bypass must establish

The two controls repeat with period
\[
\Pi=\frac{Ma}{\alpha_{46}}<2^{210}
\]
in \(u\). Each control remains valid on an interval of radius \(1\), since both \(\alpha_r<10^{-4}\). For any \(1\le d\le g\) and any prescribed residue \(z_0\bmod d\), the grid \(u=z/g\), \(z\equiv z_0\bmod d\), has spacing \(d/g\le1\). Thus every real enclosure of width \(\Pi+2\) contains both kinds of control even after imposing that numerator residue.

The remaining mathematical target is therefore an **absolute phase restriction** for the specific \(N/g\), or a new relation involving the full pole lift. For a low-mark veto alone, it suffices to put the actual \(N/g\bmod\Pi\) outside the admissible slope intervals for both cofactors, with the known one-sided center error included. The relative positions of the two centers, the six finite reads, and the middle-height inequalities do not force that restriction.

### Replay


Run `python -I -S check.py`. The finite cells and rational grid controls are for a variable common phase; neither actual native power block has been read or assigned a residue. No marked ordinary-height target is asserted.
