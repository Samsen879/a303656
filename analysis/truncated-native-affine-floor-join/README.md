The sparse three-block join transfers to truncated rectangles by counting affine congruences in the repeat coordinates. The finite calculation keeps the actual interval endpoints and uses Euclidean floor sums, so its cost depends on the lower-order cells and their active rows. It does not enumerate the raw lifted period.

On the native four-prime panel, moving one rectangle by a single lower period leaves **every lower-cell multiplicity and every pinned-row result unchanged**, but changes the survivor count from **1,373,272 to 1,373,265**. The complete-period extrapolation is the same for both and lies between them.

## Exact finite join

Use earlier shifts \(h=9^{u_0+K_xi}+25^{v_0+K_yj}\), with \(i\in I,\ j\in J\) in half-open integer intervals. At an inert prime \(p\), a depth-two row \(a_p\bmod p^2\) rejects precisely when \(a_p-h\) has valuation one. Let \(T_x,T_y\) be the two lcms of the mod-\(p\) orders.

In a lower cell write \(i=i_0+T_xs,\ j=j_0+T_yt\). The truncation gives actual consecutive intervals for \(s,t\). Set \(X_p=9^{u_0+K_xi_0}\bmod p^2\) and \(Y_p=25^{v_0+K_yj_0}\bmod p^2\). A row with \(a_p\not\equiv X_p+Y_p\bmod p\) survives everywhere in the cell. On a low hit, survival is the equation
\[
\alpha_p s+\beta_p t=\gamma_p\pmod p,
\]
where
\[
\alpha_p=X_p(9^{K_xT_x}-1)/p,\qquad
\beta_p=Y_p(25^{K_yT_y}-1)/p,\qquad
\gamma_p=(a_p-X_p-Y_p)/p
\]
are read modulo \(p\). This is the binomial expansion modulo \(p^2\). When both coefficients vanish, the row is decided on the cell. Otherwise at least one repeat digit is live.

For all live rows with \(\beta_p=0\), combine their equations into \(s\equiv r\bmod N\). Combine the rest into \(t\equiv A s+B\bmod M\). Both combinations are exact by CRT on distinct primes. With \(s=r+Nk\), the count of \(t\in[c,d)\) is
\[
\left\lfloor\frac{d-1-A(r+Nk)-B}{M}\right\rfloor
-
\left\lfloor\frac{c-1-A(r+Nk)-B}{M}\right\rfloor.
\]
Sum over the clipped \(k\)-interval. Two Euclidean floor sums evaluate this in \(O(1+\log M)\) arithmetic iterations after CRT. For the recurrence, first extract the integer quotients of \(a,b\) in \(\sum_{i<n}\lfloor(ai+b)/m\rfloor\). With \(0\le a,b<m\), write \(an+b=mq+r\). Counting the same lattice points by their other coordinate gives \(\sum_{i<q}\lfloor(mi+r)/a\rfloor\) when \(q>0\), and zero otherwise. This justifies the signed-input implementation below.

The native sparse join starts with the pinned \(23^2\) row. Its lower period is \(11\) on each axis. Only six of those \(121\) base cells hit, so six affine counts give its exact truncated survivor total. Then lift the low-hit sets of the other three rows into the \(T_x\times T_y\) grid. Only cells in their union require a correction. Skip any cell already rejected by \(23^2\). In every other occupied cell, replace its full rectangle multiplicity by the affine count for its active rows. The correction is exact even where all three free rows hit together.

There is also a boundary bound when every active equation has both coefficients nonzero, as in this panel. Then \(N=1\), and \(t=As+B\bmod M\) is a permutation. Full \(M\)-periods of either repeat interval contribute exactly the uniform count. If their lengths have residues \(r_x,r_y\bmod M\), the remaining discrepancy is at most
\[
\min(r_x,M-r_x,r_y,M-r_y).
\]
Indeed the remainder is the intersection count of two residue intervals under the permutation, minus \(r_xr_y/M\). Complementing either interval reverses the discrepancy, giving all four bounds. Summing over just the occupied, admitted correction cells gives a boundary bound without a raw-period term.

## Native replay results

Use \(K_x=35,\ K_y=19425\), with blocks \(\{23,67\},\{5107\},\{24151\}\) and residues \((114,54,2,2)\). The lower periods are \((759,253)\). The raw lifted periods are \((6272166150921,2090722050307)\). Only **11,613** of the \(192,027\) lower cells enter the correction support. After the pinned check, the tested rectangles use 11,060 one-row, 289 two-row and four three-row corrections.

| \(I\) | \(J\) | Literal survivors | Uniform free-digit extrapolation |
|---|---|---:|---:|
| \([0,1518)\) | \([0,1012)\) | **1,373,272** | \(11348316340983720/8263723519\) |
| \([0,1518)\) | \([253,1265)\) | **1,373,265** | \(11348316340983720/8263723519\) |
| \([37,1890)\) | \([29,706)\) | **1,121,903** | \(9271067989007588/8263723519\) |

The first two rectangles contain complete *lower* periods on both axes, so their extrapolation also equals their area times the complete-period survival fraction. The third extrapolation uses the exact incomplete lower-cell multiplicities. Translating by \(253\) changes the actual higher-digit intercepts while preserving the lower-cell data. Averaging such translations over complete repeat periods would recover the uniform extrapolation by CRT. A single truncated rectangle can lie on either side of that average.

These are distinct earlier shifts for actual diagonal endpoints. Let \(\Omega\) be the lcm of the unstripped orders modulo the four prime squares and take \(m=4K_xK_y\Omega r\) for \(r\ge1\), with \(u_0=m,\ v_0=0\). Then the endpoint is \(2\) at every prime square and all four rows are legal. For \(0\le i,j<\Omega\), the shifts lie in \(m\le u<m+m/4,\ 0\le v<m/2\). The inequalities \(9^5<25^4\) and \(5<9\) imply \(h<H_m\), and consecutive \(9^u\) terms differ by more than the full range of the second summand.

A **strict diagonal sublevel** in any such rectangle can also be handled by at most three disjoint rectangles. First clip each axis to terms below \(H\). Each axis has at most one remaining term at least \(H/2\), since successive terms grow by a factor greater than two. The two low parts form one rectangle. Each high term contributes at most one more rectangle, by truncating the opposite axis at the strict cutoff \(H\) minus that term. Two high terms together are excluded. The replay checks a control at \(H=9^7+25^7\) where all three pieces are present. The results count survival on the specified panels.



## Replay

Run `python truncated_join.py`. The script compares the exact calculation with the literal oracle at the listed endpoints.
