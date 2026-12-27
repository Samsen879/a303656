# CORE-X231 · Four-square orbits and exact power coordinates

This is a height obstruction and a transport theorem for the even-even subproblem of A303656. The prescribed-target existence question remains open.

Work on the integral sphere $S_n=\{x\in\mathbb Z^4: |x|^2=n\}$, with signed, ordered coordinates. Its nonemptiness follows from four squares. Write $t(x)$ for the positive gcd of the coordinates and $S_n(t)$ for the layer of content $t$. Count pins by

$$
P(n)=\#\{(a,b,j,k)\in\mathbb Z^2\times\mathbb Z_{\ge0}^2:
             a^2+b^2+9^j+25^k=n\}.
$$

A hit means two **different** coordinates have absolute values $3^j,5^k$, in either order. This includes $(j,k)=(0,0)$ when two coordinates have absolute value one, and includes $a=b=0$. Every hit is primitive. Signed permutations are free. Taking absolute values gives nonnegative squares and exponents $c=2j,d=2k$.

For $g\in O_4(\mathbb Q)$ let $D(g)$ be the least positive integer making $D(g)g$ integral. Define

$$
B_H(x)=\{gx\in\mathbb Z^4:g\in O_4(\mathbb Q),\ D(g)\le H\},\qquad H\ge1.
$$

All choices may depend on the actual input. The height bound applies to the **reduced composite matrix**, so cancellations across arbitrarily long words are allowed.

## Results

1. **Exact transport.** For $x,y\in S_n$, some $g$ with $gx=y$ satisfies
   $D(g)\le\sqrt n/\gcd(t(x),t(y))$. In particular $B_{\sqrt n}(x)=S_n$. Every admissible $g$ factors into signed permutations and moves of prime reduced denominator. Every intermediate vector can be kept integral, and the product of the prime denominators is exactly $D(g)$. Thus the same ball results from bounding that product. The bound $\sqrt n$ is attained for infinitely many inputs with actual mixed pins.
2. **A growing orbit.** Uniformly for every start,
   $|B_H(x)|\gg\min(H,n/t(x)^2)$. In particular the small-height obstruction below persists for primitive starts with at least a constant times $H$ distinct outputs when $H\le\sqrt n$.
3. **Few good starts at a prescribed target.** For every nonempty layer, the fraction of $x\in S_n(t)$ whose ball hits any pin is bounded by a constant times

   $$
   \frac{H^2}{n}\, P(n) F(t)G(n),
   \qquad
   F(t)=\prod_{p^a\parallel t,\ p>2}\frac{(2a+1)^2}{(1-1/p)^2},
   \qquad G(n)=\prod_{p\mid n,\ p>2}(1+C/p)
   $$

   with $C=42$. If $t>H$ the fraction is zero. The product of the three arithmetic factors is bounded by $n^{o(1)}$ uniformly in $t$. For every fixed $0<\epsilon<1/2$ and $H=n^{1/2-\epsilon}$ the fraction is at most $n^{-2\epsilon+o(1)}$. This holds separately at every $n$, including denominators sharing primes with $n$.
4. **Nonvacuity on many targets.** For $\gg X$ integers $n\equiv7\bmod8$ in $[X,2X]$, one has $P(n)\asymp\log^2 n$, $G(n)\ll1$ and $\gg\log n$ distinct mixed exponent pairs with both exponents growing. On these targets the fraction of successful primitive starts is $O(H^2\log^2 n/n)$. Hence almost all primitive starts fail for $H=o(\sqrt n/\log n)$ even here. On this progression odd $c$ is impossible by reduction modulo 8, but odd $d$ is still available.

[Transport and prime moves](transport.md) proves item 1, including the lattice constant. [Counting starts and outputs](counting.md) proves items 2 and 3. [Actual mixed powers](density.md) proves item 4.

The quaternion starting point is the [odd-norm division in X50](../CORE_X50_TWO_SIDED_ODD_NORM_DIVISION.md), at integration commit 8f548b4f0b8222cc48808a6609aefc6d57b082e7. We apply division to moves between fixed vectors on the sphere of $n$ itself. All other estimates needed here are derived in the notes.

## Exact checks

**Primitive start.** At $n=711$ and $x=(11,13,14,15)$ the least denominator for a hit is 5. Indeed

$$
\frac15
\begin{pmatrix}
1&2&2&-4\\
2&-1&4&2\\
2&4&-1&2\\
4&-2&-2&-1
\end{pmatrix} x=(1,19,18,-5).
$$

The numerator has row Gram matrix $25I$. In Hamilton coordinates its action on $z$ is $U\bar z\bar V$ with $U=(1,2,0,0)$ and $V=(1,0,-2,0)$, both of norm 5. Thus $U\bar x\bar V=(5,95,90,-25)$ gives actual two-sided cancellation even though $5\nmid711$. Denominator 1 gives signed permutations. Even reduced denominators cannot give integral outputs at odd norm. After clearing an even denominator, a row with an odd entry has all entries odd modulo 2 by its squared length modulo 4, and has odd dot product with $x$.

At denominator 3 the only possible numerator rows are signed permutations of $(3,0,0,0)$ or $(2,2,1,0)$. Keep one sign with first nonzero entry positive. To reproduce the following entire filter, take all coordinate permutations of each pattern, all signs on nonzero entries subject to that convention, and retain $|r\cdot x|\in\{3,9,15,27,75\}$. These are all possible pins times 3, since $\sqrt{711}<27$.

| $\lvert r\cdot x\rvert/3$ | Rows |
|---|---|
| 3 | $(1,0,2,-2), (1,2,-2,0), (2,0,-2,1)$ |
| 5 | $(0,1,-2,2), (1,-2,0,2)$ |

The cross dot products in table order are $(-8,-3),(6,-3),(6,4)$. No two suitable rows are orthogonal. This excludes every smaller denominator, with either orientation and any exponent choices.

**Imprimitive start and sharpness.** For arbitrary $j,k\ge1$, set
$m=(2+9^j+25^k)/2$. Then

$$
m^2=(m-1)^2+1+9^j+25^k .
$$

From $x=(m,0,0,0)$ every hit $y$ needs $m\mid D(g)$ because $D(g)y$ is divisible by $m$ and $y$ is primitive. Left multiplication by the quaternion $y/m$ reaches that point. Thus the exact minimum is $\sqrt n=m$, even allowing every other power pair.

For $j=k=1$, $m=18$, take quaternion coordinates in order $1,i,j,k$ and left multiply successively by $q/3,r/3,s/2$ where

$$
q=(2,0,2,1),\quad r=(2,2,1,0),\quad s=(1,-1,-1,-1).
$$

Their numerator norms are $9,9,4$. The intermediate points are $6q$, $2rq=(4,10,8,12)$ and $srq=(17,1,3,5)$, all of norm 324. Each denominator cancels on the actual current vector.

**Layer counts.** For a check of the content formula in [counting](counting.md), the exact signed, ordered counts on these two spheres are

| $n$ | $t=1$ | $t=2$ | $t=3$ | $t=6$ | $t=9$ | $t=18$ |
|---|---:|---:|---:|---:|---:|---:|
| 711 | 7680 | 0 | 640 | 0 | 0 | 0 |
| 324 | 1728 | 864 | 192 | 96 | 16 | 8 |

No other contents occur. To reproduce, group all ordered pairs of integers in $[-\lfloor\sqrt n\rfloor,\lfloor\sqrt n\rfloor]$ by squared length. For each length $s$ from 0 to $n$, combine each pair at $s$ with each at $n-s$ and count the four-coordinate gcd.

## What remains

Transport constructs a move once two endpoints are known. At full height the ball contains a hit exactly when $P(n)>0$. A pointwise construction must still produce the pinned endpoint or select a successful move without assuming one. A special arithmetic choice of the starting vector could lie in the exceptional set of item 3. The estimate does not preclude that choice, or chains with only a per-step bound and unbounded total height.

Modulo 8 an even-even hit needs $n\equiv2,3,4,6,7$, since the shifts sum to 2 and the two-square residues are $0,1,2,4,5$. Missing that subproblem never certifies full-menu failure. No modular survivor is used as a two-square representation.
