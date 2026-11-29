**All three pairwise block-survival laws can agree while the triple survival count differs.** This happens on a native \(9/25\) panel even when the reduced scopes form a tree and the three block outcomes are pairwise independent. On the same four primes, leaving one actual mod-3 digit live gives a triangle. Six affine-line sums suffice to join that triangle without building a dense three-coordinate table.

## When a tree suffices

Work on a complete exponent period with one legal residue per inert prime. At depth two, first freeze both axes modulo the lcms of all mod-\(p\) orders. A row whose lifted order fails to divide one of those lcms has a free physical digit on that axis. On a low hit it survives with fraction \(1/p\), since the higher power read is affine with nonzero slope in that digit. Off the low hit it survives with fraction \(1\). A row whose lifted orders both divide the lcms retains its literal mod-\(p^2\) test. The free digits at distinct physical primes can be counted independently after fixing the lower reads, by CRT.

Now use the reduced scopes of the three blocks. An exponent coordinate can be split into independent prime-power digits over a complete period, with each block reading the digits required by its actual orders. Write \(S_A,S_B,S_C\) for their scopes and \(f_A,f_B,f_C\) for their reduced survival weights.

A tree with \(A\) in the middle suffices if
\[
S_B\cap S_C\subseteq S_A.
\]
Indeed, after fixing \(S_A\), the two leaves use disjoint remaining digits. The exact answer is
\[
\mathbb E\!\left[
  f_A\,
  \mathbb E(f_B\mid S_A\cap S_B)\,
  \mathbb E(f_C\mid S_A\cap S_C)
\right].
\]
For three blocks, a tree on the original scopes has the running-intersection property precisely when some middle block satisfies this condition. The messages retain functions on separator cells. Replacing them by pairwise survival totals loses information, as the following example shows.

## A native tree and triangle on the same four primes

Use \(H_m=9^m+25^m\) and earlier shifts with
\[
u=m+K_xi,\qquad v=19425j,\qquad h=9^u+25^v.
\]
The blocks are \(A=\{23,67\}\), \(B=\{5107\}\), \(C=\{24151\}\), all at depth two. Fix the residues \(54,2,2\) at \(67,5107,24151\). At \(23\) compare \(22\) and \(114\bmod529\), both with low digit \(22\).

With \(K_x=35\), the mod-\(p\) order pairs in the listed prime order are
\[
(11,11),\quad(11,11),\quad(69,1),\quad(3,23).
\]
The \(23^2\) digit is pinned on both axes. Each of the other rows has a free lift. After averaging the private \(11\)-digits of \(A\), the three scopes are
\[
 A:(x,y),\qquad B:(x,z),\qquad C:(y,z),
 \qquad x=i\bmod23,\quad y=j\bmod23,\quad z=i\bmod3.
\]
They form a genuine triangle. In particular, the \(B\)-weight changes only at \((x,z)=(0,0)\), and the \(C\)-weight changes only at \((y,z)=(0,0)\), so each really uses both its arguments.

Changing \(K_x\) to \(105\) freezes the mod-3 digit. The order pairs become \((11,11),(11,11),(23,1),(1,23)\). The scopes are now \(A:(x,y), B:x, C:y\), with exact leaf messages of length \(23\).

In both cases the conditional \(A\)-weight on the shared \(23\times23\) grid is \(U(x,y)/8107\), where \(8107=121\cdot67\). The actual \(11\times11\) base cells give
\[
U(x,y)=7441+67\sum_{\ell=1}^{6}\mathbf 1_{x+b_\ell y=c_\ell},
\qquad b_\ell\ne0 \pmod {23}.
\]
To obtain the lines, fix one base cell \((i_0,j_0)\bmod11\), write the full indices as \(i_0+11t_x,j_0+11t_y\), and expand the powers modulo \(529\). The two coefficients are nonzero. On a match modulo \(23\), survival requires equality modulo \(529\), giving the line after substituting \(t_x=(x-i_0)/11,\ t_y=(y-j_0)/11\bmod23\). On a nonmatch the row survives everywhere. The replay verifies every base cell and line.

Each line meets each horizontal and vertical fibre once. Thus every row sum and column sum of \(U\) is \(23\cdot7441+402\), for either upper digit. This proves that all pairwise laws agree between the two assignments, even conditional on each value of \(z\). In the tree case, each pair is also independent. Yet \(U(0,0)\) changes from \(7441\) to \(7575\). In the triple product, the two leaf exceptions meet precisely at \((x,y,z)=(0,0,0)\). All other terms in the expansion use only the fixed one-axis marginals. Writing \(Z\) for the number of values of \(z\), the change in triple survival is therefore
\[
\frac{134}{8107}\,
\frac{(1-1/5107)(1-1/24151)}{23^2 Z}.
\]

| Prefix \(K_x\) | Triple survival at \(a_{23}=22\) | Triple survival at \(a_{23}=114\) | Increase |
|---:|---:|---:|---:|
| \(35\), triangle | \(20558304624585/22997942553377\) | \(20558544095985/22997942553377\) | \(155400/14924037997\) |
| \(105\), tree | \(19358482498625/22997942553377\) | \(19359200912825/22997942553377\) | \(466200/14924037997\) |

In each case the two results lie on opposite sides of \(\Pr(A)\Pr(B\cap C)\). This also follows from \(7441<7441+402/23<7575\).

## Width and arithmetic scope

Dense elimination of \(z\) in the triangle forms a \(23^2\)-entry message, requiring \(23^2\cdot3=1587\) product terms. The sparse join instead sums, for each \(z\), a product of two column totals for the constant part and
\[
\sum_{y\bmod23}f_B(c_\ell-b_\ell y,z)\,f_C(y,z)
\]
for each line. It requires **414 line products** after forming the seven aggregate keys from the \(121\) base cells. The largest shared table used by this sparse calculation has \(23\cdot3=69\) entries. With \(z\) frozen, there are 138 line products and the largest leaf table has 23 entries. The independent oracle iterates the literal lower-order rectangles of sizes \(759\times253\) and \(253\times253\), respectively, with the \(23^2\) row evaluated at full precision.

For literal earlier shifts, let \(\Omega\) be the lcm of the unstripped orders of \(9,25\) modulo the four prime squares. Take \(m=4K_x\cdot19425\cdot\Omega r\), \(r\ge1\), and \(0\le i,j<\Omega\). Then \(H_m\equiv2\) at each prime square, so all specified residues are legal. The shifted exponents lie in \(m\le u<m+m/4\), \(0\le v<m/2\). Using \(9^5<25^4\) and \(5<9\) gives \(h<H_m\), and the gap between successive \(9^u\) terms exceeds the range of the second term, giving distinct numerical shifts. The complete rectangle realizes the uniform period counts. These results concern survival on the specified finite panel.



## Replay

Run `python triple_join.py`. Exact pairwise-law equality does not imply equality of the triple survival law.
