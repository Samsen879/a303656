# CORE-X30 · A width bound for positive Gaussian projections

The base is `7ea0bae8525f603dd5c70a12a83c3bc7918376f8`. The comparison with [#3858](https://github.com/Samsen879/a303656/pull/3858) uses head `a0f92d4dec8bb73c42e161db566755e0fe5dbfc7`. That result constrains multiplicative transfers between residuals. The bounds below use integer Gaussian coordinates with positive multiplicities.

## Projection class

Fix a target interval $[X,2X]$, with $X\ge2$. For each exponent pair with $s=3^c+5^d\le2X$, give the projection a finite, preassigned family of strips in the Gaussian plane. Each strip is the region between two parallel lines, including its boundaries, with Euclidean width $w\ge0$. Families can depend on $X$, the progression under study and the exponent pair. Their orientations and offsets are unrestricted. At a target $n$ the projection can accept a pair only if a lattice point $z$ in its strips has $|z|^2=n-s$. One can allow all four quadrants and zero. Taking absolute values recovers nonnegative coordinates. Define $B(X)$ by summing $1+w$ over all strips with their exponent-pair multiplicities.

**Width bound.** The projection can witness at most $C\sqrt X B(X)$ distinct targets in $[X,2X]$, for an absolute constant $C$. Thus $B(X)=o(\sqrt X)$ rules out coverage of every sufficiently large term of any fixed arithmetic progression.

**Missed genuine witnesses.** Fix a progression $n\equiv r\pmod q$. Suppose there is one legal exponent pair with shift $s_0$ and one pair of coordinate residues $u,v\pmod q$ with $u^2+v^2+s_0\equiv r\pmod q$. There are at least $c_q X/\log X$ distinct represented targets in this progression in $[X,2X]$ for all sufficiently large $X$. If $B(X)=o(\sqrt X/\log X)$, at least $c_q X/(2\log X)$ of them have no witness in the projection for **any** legal pair. The threshold for sufficiently large $X$ can depend on $s_0$.

In particular, if each pair has one strip of width at most $W(X)$, then $B(X)=O((1+W(X))(\log X)^2)$ by the exact inequalities $3^c,5^d\le2X$. The first conclusion applies for $W(X)=o(\sqrt X/(\log X)^2)$, and the second for $W(X)=o(\sqrt X/(\log X)^3)$. For example, each exponent pair can choose its own rotated strip of width $X^{1/4}$ and both conclusions still hold.

## Proof of the width bound

Every accepting lattice point lies within radius $R=\sqrt{2X}$. Center a closed unit square at each point of the lattice in a given strip and disk. The squares have disjoint interiors. They lie in the disk of radius $R+1$ and a strip of width at most $w+2$. In orthonormal coordinates parallel and perpendicular to the strip, their union has area at most $2(R+1)(w+2)$. Each counted lattice point and exponent pair gives one target. Summing over strips gives the bound even when squares from different strips represent the same target. A fixed progression contributes $X/q+O(1)$ targets to this interval.

## Full two-dimensional construction and its multiplicities

Use the fixed shift $s_0$ in the stated hypothesis. Choose all integers $a,b$ in $[3\sqrt X/4,7\sqrt X/8]$ with $a\equiv u$ and $b\equiv v\pmod q$. Each gives the explicit witness $(a,b,c_0,d_0)$ at $n=a^2+b^2+s_0$. These targets are in the required progression, and the square box gives $9X/8\le a^2+b^2\le49X/32$, so they lie in $[X,2X]$ for large $X$. There are at least $X/(256q^2)$ pairs when $X$ is large enough.

To handle collisions, let $D(R)$ count ordered pairs of vectors $z,z'\in\mathbb Z^2$ in the disk of radius $R$ with $|z|^2=|z'|^2$. Take $U=z-z'$, $V=z+z'$. These satisfy $U\cdot V=0$ and have length at most $2R$. The map to $U,V$ is injective. The case $U=0$ has $O(R^2)$ pairs. Otherwise write uniquely $U=g h$, with $g\ge1$ and $h=(h_1,h_2)$ a signed primitive integer vector. Orthogonality and primitivity give $V=k(-h_2,h_1)$ with $k\in\mathbb Z$. For a given $h$ with $|h|\le2R$, there are at most
$$
\left\lfloor\frac{2R}{|h|}\right\rfloor
\left(2\left\lfloor\frac{2R}{|h|}\right\rfloor+1\right)
\le\frac{12R^2}{|h|^2}
$$
choices. Group by $j=\max(|h_1|,|h_2|)$. There are at most $8j$ vectors in each group and $|h|\ge j$. The resulting harmonic sum gives $D(R)=O(R^2\log(2R))$.

If $m_n$ counts the witnesses from the square box, then $\sum m_n^2\le D(\sqrt{2X})$. Cauchy–Schwarz gives at least $(\sum m_n)^2/\sum m_n^2\gg_q X/\log X$ distinct targets. Subtract the width bound to obtain the asserted number of missed represented targets. As a concrete instance, take $s_0=2$, $q=8$, $u=1$, $v=2$, giving $n\equiv7\pmod8$. In that progression the square box produces genuine witnesses with both coordinates of order \(\sqrt X\).

The class requires the strip families to be fixed across the interval. A different family at each target, or a full two-dimensional search, falls outside the width bound. The square-box construction supplies exact witnesses at its image targets. Whether every individual target in a full progression belongs to the image of the unrestricted two-exponent menu remains open here.
