# CORE-X46 — Exact inversion of unrestricted quaternion lifts

The unrestricted inverse has a complete local description. A positive-depth lift adds only a divisibility condition to an already pinned representation. There is an entire progression of targets for which every positive-depth lift fails, including infinitely many explicitly represented targets. The unrestricted conjecture remains open.

## Inverse fibers in the integral quaternion ring

Use the conventions of [#3876](https://github.com/Samsen879/a303656/pull/3876). Write \(Q=Z+Wj\), \(q=\alpha+\beta j\) with Gaussian coordinates, \(N(q)=3^k\), \(k\ge1\), and \(N(W)=5^d\). All unit and mixed conjugate choices \(W=u(2+i)^h(2-i)^{d-h}\), \(0\le h\le d\), are allowed, including \(d=0\).

If \(Q=qP\) with \(P\) integral, then \(q\) is primitive at 3, since \(W\) is a unit modulo 3. Both \(\alpha,\beta\) are units modulo \(3^k\): their norms sum to zero modulo 3, and a Gaussian norm vanishes modulo 3 only when both integer coordinates vanish. Set \(m=3^k\). The inverse is
\[
P=\frac{(\bar\alpha Z+\beta\bar W)+(\bar\alpha W-\beta\bar Z)j}{m}.
\]
Thus integrality is equivalent to \(Z\equiv-\beta\bar W/\bar\alpha\bmod m\). Indeed, this congruence gives \(\bar Z\equiv-\bar\beta W/\alpha\), so the second numerator also vanishes modulo \(m\) by \(N(\alpha)+N(\beta)=m\).

Conversely, take any pinned integral \(Q\) with \(3^k\mid N(Q)\). To divide once, use \(\alpha=1+i\) and \(\beta\in\{1,-1,i,-i\}\). The four values \(-\beta/\bar\alpha\bmod3\) exhaust the four elements of norm \(-1\) in \(\mathbb Z[i]/3\), so exactly one choice gives \(Z/\bar W\) modulo 3. The quotient is primitive at 3, since otherwise \(Q\) would be divisible by 3. If its norm is still divisible by 3, both Gaussian coordinates are units modulo 3 by primitivity and anisotropy. Repeat \(k\) times and multiply the factors. This constructs a norm-\(3^k\) left divisor, with no constraint on the final predecessor coordinates. For a prescribed divisor the integral predecessor is unique by the inverse formula.

For fixed \(W\), the resulting output residue classes are exactly the solutions of \(N(Z)\equiv-N(W)\bmod 3^k\). There are \(4\cdot3^{k-1}\) such classes: modulo 3 each coordinate is nonzero and there are four choices, and each class lifts to exactly three at each next step. The latter follows by writing \(Z=x+iy\) and varying the next digits \(u,v\) of \(x,y\); the new norm digit is shifted by \(2xu+2yv\bmod3\), a nonzero linear form. Thus the permitted divisor cosets fill the entire local norm fiber. The exact physical row still requires the equality \(N(Z)=n-3^c-5^d\ge0\), with no approximation from the local fiber.

In particular, for a legal \(c,d\), a positive-depth lift at depth \(k\) exists exactly when \(3^k\mid n-3^c\) and \(n-3^c-5^d\) is a two-square norm. This includes zero on the residual boundary.

## A progression missed by every positive depth

On \(n\equiv1\bmod12\), divisibility by 3 forces \(c=0\), but then every \(n-3^0-5^d\) is \(3\bmod4\). Thus there are no pinned outputs at any positive depth on the whole progression. This remains true with arbitrary products of the allowed integral factors.

## Independent square construction and finite-menu obstruction

On the subprogression \(n\equiv1\bmod24\), every representation has odd \(c,d\): reduction modulo 4 forces odd \(c\), and if \(d\) were even then the residual would be \(5\bmod8\), outside the two-square residues. There are explicit representations on this progression by taking
\[
n=8+(6u+1)^2+(12v+4)^2,\qquad c=d=1,\quad u,v\ge0.
\]
Both squares are \(1\bmod3\), while their sum is \(1\bmod8\). This produces \(\gg X^{3/4}\) distinct targets up to \(X\). Restrict \(6u+1\) to \([\sqrt X/3,\sqrt X/2]\) and \(12v+4\) to \([4,X^{1/4}/4]\). Consecutive allowed first squares differ by more than \(4\sqrt X\), and the entire second-square range lies below \(\sqrt X/16\). Each pair then gives a distinct target.

Trying to cover an entire progression by a fixed finite set of pairs has an independent obstruction. On any progression \(n\equiv r\bmod M\), assign a distinct prime \(p_s\equiv3\bmod4\), \(p_s\nmid M\), to each distinct shift \(s\) from those pairs, and impose \(n\equiv s+p_s\bmod p_s^2\). CRT gives a subprogression on which every specified residual has valuation one at its assigned prime. Take \(n>\max s\) so all tested rows are physically legal and positive. Thus a proof of full progression coverage must use an unbounded menu; this construction imposes no condition on rows outside the selected set.

The local inverse and the independent square construction give different conclusions. The former characterizes exactly which already pinned rows can be lifted at a given depth. The latter gives actual witnesses on a progression inaccessible to the lift and an obstruction to covering that progression with a finite set of shifts. Neither settles full progression coverage or provides a full-menu counterexample.
