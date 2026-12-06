The two-block join can be reduced **before** computing its shared period. A prime-square digit has no effect on the interface if one axis can still supply a free lift after all lower-order reads are fixed. If both axes are pinned, that digit can carry genuinely two-dimensional information.

The native \(q_1=11,q_2=23\) controls show both cases. In the coupled case, changing just one legal upper digit reverses the sign of the error from multiplying after conditioning on the shared mod-3 phase. The two block totals and both one-axis marginals within every ancillary cell stay fixed.

## Exact separation criterion

Use \(u=u_0+K_x i,\ v=v_0+K_y j\), with earlier shifts \(h=9^u+25^v\). Each row is at a distinct inert prime \(p\ne3\) with residue \(a_p\bmod p^{e_p}\). It rejects when the valuation of \(a_p-h\) is odd and below \(e_p\). Take \(a_p\) legal at \(H_m=9^m+25^m\).

For the union of both blocks let \(T_x,T_y\) be the lcms of their actual **mod-\(p\)** orders of \(9^{K_x},25^{K_y}\), respectively. Define
\[
s_p=\min\bigl(e_p,\ v_p(9^{K_xT_x}-1),\ v_p(25^{K_yT_y}-1)\bigr).
\]
Then compute row \(p\)’s two effective periods as the actual orders modulo \(p^{s_p}\). Let \(L_{A,x},L_{A,y}\) and \(L_{B,x},L_{B,y}\) be the lcms of those effective periods in each block.

Here is why the reduction is exact. Fix \(i\bmod T_x,j\bmod T_y\). If \(s_p<e_p\), an axis attaining the minimum supplies every value in the appropriate coset modulo \(p^{e_p}\), uniformly over its repeat digits. Indeed, raising \(1+p^s b\), \(p\nmid b\), to the \(p\)-th power increases the valuation of its difference from \(1\) by exactly one. The other axis stays in the same coset. For distinct rows the remaining digits use distinct physical primes, so counting these digits by CRT multiplies the row survival fractions conditional on the fixed lower reads. If \(s_p=e_p\), the row is already decided. In either case its conditional survival fraction is a function of \(9^u+25^v\bmod p^{s_p}\).

At depth two this gives a particularly simple rule. If either lifted order fails to divide the corresponding \(T_x\) or \(T_y\), the row has a free lift. Its survival fraction is \(1/p\) on a low hit and \(1\) otherwise. If both lifted orders divide, retain the literal mod-\(p^2\) test.

The exact separator after this reduction is
\[
D_x=\gcd(L_{A,x},L_{B,x}),\qquad D_y=\gcd(L_{A,y},L_{B,y}).
\]
For each separator cell, average each block’s product of row survival fractions within its own period. The joint survival fraction is the mean of the products of these two cell averages. This follows because two exponent residues glue precisely when they agree modulo the gcd, and every compatible pair gives one residue modulo the lcm. In particular, if \(D_x=D_y=1\), the two reduced block totals can be multiplied. More generally, conditioning on ancillary periods that contain both \(D_x,D_y\) suffices.

## Sparse join when the common digit stays

Suppose block \(A\) retains a depth-two physical row at \(p\), and the blocks share both exponent coordinates modulo \(p\). After removing this physical digit, write \(L_x,L_y\) for block \(A\)’s base periods, with \(p\nmid L_xL_y\). Let \(D_x,D_y\) here denote the **ancillary parts** of the separator, coprime to \(p\) and dividing \(L_x,L_y\). After averaging block \(B\)’s other private coordinates, let \(b_\alpha(x,y)\) be its survival table in the ancillary cell \(\alpha\) on the two shared digits \(x,y\bmod p\).

For one \(A\)-base cell \((i,j)\), put
\[
X=9^{u_0+K_x i}\bmod p^2,\qquad Y=25^{v_0+K_yj}\bmod p^2.
\]
If \(X+Y\not\equiv a_p\pmod p\), use the whole \(B\)-table for that ancillary cell. Otherwise \(A\) survives row \(p\) precisely on the affine line
\[
c_x(x-i)+c_y(y-j)=(a_p-X-Y)/p\pmod p,
\]
where \(c_x=X((9^{K_x L_x}-1)/p)L_x^{-1}\bmod p\) and \(c_y\) is the corresponding expression for \(25\). This follows by writing the actual first index as \(i+L_x t\) with \(t=(x-i)L_x^{-1}\bmod p\) and expanding modulo \(p^2\). The formula assumes at least one coefficient is nonzero. A fully ramified row is decided on the base cell itself.

Aggregate the other \(A\)-row weights by ancillary cell and normalized line. Each distinct line requires only \(p\) entries of the \(B\)-table. This avoids iterating \(p^2\) shared positions for every \(A\)-base cell. It also gives a second separation criterion. In each ancillary cell, if the \(B\)-mean on every queried line equals its whole-table mean, ancillary-conditioned multiplication is exact. For instance, this holds if the table is a sum of one-coordinate functions and both coefficients of each queried line are nonzero. Every such line meets each coordinate fibre once.

## Native controls

**The free axis removes a genuine shared period.** Take \((K_x,K_y)=(183,6771)\), \(A=\{23,67\}\), \(B=\{5107,8419\}\) with residues \(22,54,2,408\), respectively. The two active order factors are \(11,23\). The raw lifted gcd is \((23,1)\). At \(23\) the other block reads the first coordinate modulo \(23\), but the second coordinate still supplies a free lift. After contraction the block periods are \((11,11)\) and \((23,1)\). The exact survival fraction is
\[
\frac{15595}{16951}\frac{39257653}{42995833}
=\frac{612223098535}{728822365183}.
\]

**Both axes pinned, with real shared ancillary periods.** Take \(K_x=K_y=5\), \(A=\{23,331\}\), \(B=\{47,139\}\). Their mod-\(p\) orders on both axes are \(11,33,23,69\), respectively. The \(23^2\) row stays literal, and the common effective separator is \((69,69)\), comprising \(3\) and \(23\) on each axis. Fix residues \(54,2,3\) at \(331,47,139\). The two alternatives \(114,528\bmod529\) at \(23\) have the same low digit \(22\) and are both legal.

| \(a_{23}\) | Exact joint survival | Exact joint minus multiplication conditioned on mod \(3\) |
|---:|---:|---:|
| 114 | \(5552469959/6018023209\) | \(-55442/1254512391\) |
| 528 | \(16659035087/18054069627\) | \(57488/1254512391\) |

In both cases the mod-3-conditioned product is \(34830798043/37749418311\). Both coefficients in each relevant \(23\)-line are nonzero, so changing the intercept preserves the one-axis marginals on **each** mod-3 cell. Thus even retaining those marginals and conditioning on the real ancillary periods does not recover the join. The line method uses \(33^2\) base cells and 63 aggregate keys, including nine whole-table terms. A separate \(759^2\) enumeration checks both results.

These are actual earlier shifts for infinitely many diagonal endpoints. For each fixture let \(\Omega\) be the lcm of the ordinary, unstripped orders of \(9,25\) modulo the listed prime squares. Take \(m=4K_xK_y\Omega r\) for any integer \(r\ge1\). Then \(H_m\equiv2\) at every prime square and \(u=m+K_xi,\ v=K_yj\) with \(0\le i,j<\Omega\) lies in \(m\le u<m+m/4,\ 0\le v<m/2\). The shifts are distinct and below \(H_m\), using \(9^5<25^4\), \(5<9\), and the gap between successive \(9^u\) terms. The finite join counts only survival on these panels.



## Replay

Run `python sparse_join.py`. Verified joint probabilities are over full panels, not claims for arbitrary prescribed targets or all shifts.
