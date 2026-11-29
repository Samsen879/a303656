Depth four admits an exact finite-rectangle join. After one prefix digit, both higher equality shells become affine, one modulo \(p\) and one modulo \(p^2\). A depth-four row therefore needs at most **\(1+2p\) signed pieces per occupied low-hit cell**. The unsplit equality can genuinely be quadratic. For the native \(9,25\) row at \(7\), this already happens modulo \(7^3\).

The replay agrees with literal scans on two incomplete panels. The first has depths \((4,2,2)\) and **2,042,078** survivors. The second has depths \((4,4,2)\) and **209,028**.

## Exact parity-shell join

Fix one lower-order cell from the rectangle join. Write its two contributions as \(Xg^s,Yh^t\), with \(g,h\equiv1\pmod p\), and keep the actual clipped integer intervals for \(s,t\). Write \(E_j\) for the indicator of
\[
a-Xg^s-Yh^t\equiv0\pmod{p^j}.
\]
Off a low hit, a row survives everywhere on the cell. On a low hit, depth two has survival indicator \(E_2\), while depth four has
\[
\boxed{E_2-E_3+E_4.}
\]
Valuation two survives, valuation three rejects, and zero modulo \(p^4\) survives. Multiplying these signed decompositions across rows gives the exact joint indicator.

For one equality \(E_j\), set
\[
w=\min\bigl(j,v_p(g-1),v_p(h-1)\bigr).
\]
Its value is constant when \(w=j\). If \(a-X-Y\not\equiv0\bmod p^w\), it vanishes. Otherwise, for \(w<j\), put
\[
k=\max(0,\lceil j/2\rceil-w),\qquad Q=p^k.
\]
Fix \(s_0\bmod Q\). If the \(t\)-axis attains the minimum \(w\), there is a unique \(t_0\bmod Q\) solving the equality through precision \(p^{w+k}\). Lift it digit by digit. At digit \(d\), adding \(p^d\) to \(t_0\) changes the power by a unit times \(p^{w+d}\) modulo \(p^{w+d+1}\). If the \(s\)-axis attains the minimum instead, exchange the axes. Prefix residues with no representative in the clipped intervals can be dropped.

Now write \(s=s_0+QS,\ t=t_0+QT\), and set \(U=Xg^{s_0}\), \(V=Yh^{t_0}\). Both repeat increments are divisible by \(p^{w+k}\). Since \(2(w+k)\ge j\), all quadratic terms vanish after prefixing. The remaining equality is
\[
U\frac{g^Q-1}{p^{w+k}}S+
V\frac{h^Q-1}{p^{w+k}}T
\equiv
\frac{a-U-V}{p^{w+k}}
\pmod{p^{j-w-k}}.
\]
At least one coefficient is a unit. For \(w=1\), \(E_2\) needs no split and \(E_3,E_4\) each need at most \(p\) prefixes. For \(w\ge2\), no split is required at any of the depth-four precisions.

To join a choice of pieces, first glue their two prefixes by CRT and clip the original intervals to those progressions. Substitute the resulting progressions into each affine equality. For a remaining equation \(\alpha S+\beta T=\gamma\bmod m\), let \(d=\gcd(\beta,m)\). If \(d>1\), the unit coefficient \(\alpha\) forces one residue of \(S\bmod d\). Glue these restrictions first. After substituting that progression, divide each equation by \(d\), solve for \(T\), and glue again. The resulting constraint is one \(T\)-residue that is affine in the progression index of \(S\). Two Euclidean floor sums count it on the clipped intervals. This includes the case of a nonzero, nonunit second coefficient.

The number of branch combinations per cell is bounded by the product of the local menu sizes. The replay uses the smallest split that makes the terminal equality affine. On a very thin interval, a finer split can prune more empty prefixes. The bound here concerns branch size before that pruning, and the algorithm never scans a raw prime-power lcm.

## Why the unsplit affine method fails

Suppose \(g=1+pG,\ h=1+pH\), with \(G,H\) units, and both initial values \(X,Y\) are squares modulo the inert prime \(p\). Modulo \(p^3\), first solve the divided equality for \(t\) using just its linear terms. This gives an affine provisional root \(L(s)\) modulo \(p^2\), with slope \(\lambda=-XG/(YH)\bmod p\). The exact root is
\[
t(s)\equiv L(s)-\frac{p}{YH}
 \left(XG^2\binom{s}{2}+YH^2\binom{L(s)}{2}\right)\pmod{p^2}.
\]
The quadratic coefficient after taking out \(p\) is
\[
-\frac{XG^2(X+Y)}{2Y^2H}\pmod p.
\]
It is nonzero because \(-1\) is a nonsquare and \(X,Y\) are nonzero squares. Thus **every such two-active-axis low hit has nonzero curvature at the next precision**. An unrestricted affine graph modulo \(p^2\) intersects this equality graph in at most \(2p\) points. Matching its low affine part leaves a nonzero quadratic in \(s\bmod p\), while a differing low affine part can match on at most one low residue. Covering the equality graph by unrestricted affine graphs therefore needs at least \(\lceil p/2\rceil\) of them. This lower bound concerns that representation class.

For the actual \(p=7\) cell \(X=Y=1,\ a=2,\ g=9^{45},h=25^{45}\), the \(E_3\) root is \(t(s)=27s+7s^2\bmod49\). At \(s=0,1,2\), its values are \(0,34,33\), with second difference \(14\bmod49\). At depth four the equality roots are \(0,132,82\bmod343\), with second difference \(161\). At \(s=1\), taking \(t=0,6,34,132\) gives residuals \(742,2205,1715,0\bmod2401\), hence the four capped valuations \(1,2,3,4\).

## Mixed-depth native panels

Use primes \(7,11,19\), with \(a_p=2\) at each specified precision. Let \(L\) be the lcm of the two unstripped orders at all three prime powers. Take \(m=4Lr\) for \(r\ge1\), and count the actual labels \(h=9^{m+i}+25^j\) below \(H_m=9^m+25^m\). Then both endpoint powers are \(1\) at every prime power. The tested \(i,j<L\) give distinct earlier shifts, by \(9^5<25^4\), \(5<9\), and the gap between successive \(9^{m+i}\) terms.

| Depths at \(7,11,19\) | \(I\) | \(J\) | Survivors | Signed branch tuples |
|---|---|---|---:|---:|
| \(4,2,2\) | \([17,2314)\) | \([29,1197)\) | **2,042,078** | 3,679 |
| \(4,4,2\) | \([0,601)\) | \([13,470)\) | **209,028** | 16,219 |

Both joins have lower periods \((45,45)\) and 529 cells in the union of low-hit supports. The literal oracle finds respectively **4,174** and **428** labels that pass the other rows and have exact valuation three at \(7\). Those would pass the depth-two \(7\)-row and are excluded at depth four. The replay also checks a nonunit second coefficient, a row with both repeat valuations at least two, and a fully pinned row. These are finite panel counts.



## Replay

Run `python depth4_join.py`. Exact equality and parity shells are evaluated on the literal clipped intervals; no global-cover conclusion follows.
