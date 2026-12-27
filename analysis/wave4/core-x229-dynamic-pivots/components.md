# Growing complete transfer graphs at one target

We use [the dynamic reduction](README.md) and natural logarithms.
A transfer edge between two distinct positive residuals means an
integral Gaussian representation of their product.

**Theorem.** Fix any residue $A\bmod12$, $0<\rho<1$,
$0<\eta<1-\log 2$ and a squarefree product $P_0$ of distinct primes
$p\equiv3\bmod4$ other than 3. The empty product is allowed. Put
$K=P_0$ for odd $A$ and $K=2P_0$ for even $A$.
For every sufficiently large $X$, at least
$\gg_{\rho,\eta,K} X$ integers $n\in[X,2X]$, $n\equiv A\bmod12$, have
a set of at least

$$
                  (\log X)^{2-\log 2-\eta}
$$

distinct shifts $s=3^i+5^j\le X^\rho$ with both exponents
of order $\log X$, for which

$$
                n-s=K N(z_s),\qquad
                \gcd(\Re z_s,\Im z_s)=1.
$$

Every pair in the set admits an actual transfer with terminal content
exactly $K$. For $P_0>1$, even arbitrary further steps preserving the
exact inert parity vector, with no restriction on coefficients or
intermediate values, cannot reach a positive norm from **any** of these
vertices. For $P_0=1$ the reduction reaches $1$ or $2$, both norms.
For instance on $A=1$ one can use $P_0=1$ or $77$ with both exponents
odd in either case.

The progression and shift window are fixed before the count. The
positive-density sets for different $K$ need not coincide. For each
individual n counted, all vertices and all pairs in its set coexist.
Both sets of exponent indices grow since any row or column contains
only $O(\log X)$ cells. Zero residuals can be excluded on the **entire**
menu by discarding $O(\log^2 X)$ targets equal to shifts.

## First moment with controlled multiplicity

Put $L=\log X$, $Y=X/K$. Take the rectangular family

$$
 X^{\rho/2}\le3^i\le X^{3\rho/4},\qquad
 X^{\rho/8}\le5^j\le X^{\rho/4}.
$$

Restrict $i$ to one parity so that $s\equiv A-K\bmod4$.
This is possible since $A-K$ is even and the two shift values modulo 4
are 0 and 2. Restrict $j$ to one parity so $s\not\equiv A\bmod3$,
using $s\equiv(-1)^j\bmod3$. Then
$b_0=(A-s)K^{-1}\bmod3$ is fixed and nonzero.
There are $M\asymp_\rho L^2$ shifts. They are distinct by dominance of
the gaps between different first powers over the range of second
powers.

In the square with both coordinates in
$[3\sqrt Y/4,9\sqrt Y/10]$, take primitive $(x,y)$ with
$x\equiv1\bmod6$ and $y\equiv0$ or $4\bmod6$, choosing one class
so $x^2+y^2\equiv b_0\bmod3$. Then $n=s+K(x^2+y^2)$ lies in
$[X,2X]$ and is $A\bmod12$ since $x^2+y^2\equiv1\bmod4$. There are $\gg Y$ such vectors before
any multiplicity restriction. Möbius inversion for common divisors
coprime to 6 gives density
$\frac1{36}\prod_{p>3}(1-p^{-2})$ with error $O(\sqrt Y\log Y)$
in the count. We prove that $\gg Y$ vectors remain after requiring

$$
 \#\{\text{primitive ordered signed representations of }x^2+y^2\}
       \le L^{\log 2+\eta/2}.
$$

Here are details of this truncation. Use the full square first.
At a prime $p\equiv1\bmod4$ the zero set of $x^2+y^2\bmod p$ is
two lines, of density $\nu_p=(2p-1)/p^2$. Count these divisibilities
for $p\le Y^{1/8}$ by the random variable $J$ under uniform counting
on lattice points of the square. For one prime or two distinct such
primes of product $m$ (one prime means $m=p$), the actual joint
probability is the product of the local densities plus
$O(Y^{-1/2}+m/Y)$. This follows from CRT and counting at most $4m$
residue pairs, each coordinate count differing from its mean by at
most one. Even summed over all ordered prime pairs the errors are
$o(1)$. Thus the mean of $J$ is $\sum\nu_p+o(1)$ and its variance
is $O(1+\sum\nu_p)$ by expanding the second moment.

We have $2\sum_{p\le Y,\ p\equiv1(4)}1/p\le\log\log Y+O(1)$.
Indeed put $\sigma=1+1/\log Y$. In
$\log(\zeta(\sigma)L(\sigma,\chi_4))$ all prime-power terms are
nonnegative and the split primes contribute at least twice the sum of
$p^{-\sigma}$. Here $\chi_4$ is the nonprincipal character modulo 4.
Its L-series is positive and at most one by alternation, and
$\zeta(\sigma)\le1+\log Y$. Replacing $p^{-\sigma}$ by $1/p$
up to $Y$ costs $O(1)$ since
$\sum_{p\le Y}(\log p)/p=O(\log Y)$ by counting factors in
$\lfloor Y\rfloor!$ and using $\lfloor m/p\rfloor\ge m/(2p)$
for $p\le m$.

By Chebyshev, apart from $o(Y)$ vectors, for any fixed $\theta>0$
there are at most $(1+\theta)\log\log Y$ distinct split prime factors
of the norm, including the bounded number above $Y^{1/8}$ since the
norm is at most $2Y$. In a primitive representation each split prime
power must go wholly to one Gaussian prime or its conjugate, since a
common factor of both types would divide both coordinates by the
rational prime. Inert primes cannot occur, and the prime over 2
allows no choice. Thus there are at most four times two to the power
of this factor count many primitive representations. Taking
$\theta\log 2<\eta/2$ proves the truncation, even after restricting to
the chosen primitive residue classes.

Let $F(n)$ count the retained representations summed over all shifts
in this rectangle. The preceding argument gives $\sum_n F(n)\gg M Y$.

## Second moment over genuine power differences

For distinct $s,t$, contributions to the same n require
$K\mid t-s$. Set $h=(t-s)/K$. The number of vector pairs $v,w$ of
length at most $\sqrt{2Y}$ with $|v|^2-|w|^2=h\ne0$ is

$$
              O\left(Y\sum_{g\mid |h|}1/g\right).
$$

Indeed write $v-w=g u$ with $g>0$ and $u$ primitive, so $g\mid h$.
The equation $2u\cdot w=h/g-g|u|^2$ places $w$ on a line of lattice
spacing $|u|$ if there are solutions. Sum $O(1+\sqrt Y/|u|)$ over
$0<|u|\le2\sqrt{2Y}/g$ to get $O(Y/g)$ by unit annuli.
For $s=t$, the same sum over all $g\le2\sqrt{2Y}$ plus $v=w$
costs $O(Y\log(2Y))$.

For clarity, the mean of the divisor sum of the differences is bounded
uniformly. Dropping factors of 3 and 5 from its divisors costs at most
a constant by geometric summation. For $(m,15)=1$, $m>1$, let
$r_m=\operatorname{ord}_m(3)$. For each first shift and each second
5-exponent, a congruence of shifts fixes at most one class of the
second 3-exponent modulo $r_m$, since 3 is a unit. Thus the number of
ordered pairs with $m\mid t-s$ is $O_\rho(M^2(1/r_m+1/L))$.
Only $m\le X$ is needed for nonzero differences. After weighting by
$1/m$ the $1/L$ term sums to $O(1)$ relative to $M^2$.

To see that $\sum_{m>1,(m,15)=1}1/(m r_m)$ converges, all $m$ with
$r_m\le H$ divide $P_H=\prod_{1\le j\le H}(3^j-1)$, with
$\log P_H=O(H^2)$. Their reciprocal sum is at most
$\prod_{p\mid P_H}(1-1/p)^{-1}$. For $H\ge2$, primes above $H^2$
cost a bounded factor by the bound on their number. For primes up
to $H^2$ the logarithm of the product is $O(1+\log\log(H^2))$,
by the same zeta estimate above with no character and the factorial
bound. Thus the reciprocal sum grows at most as a fixed power of
$\log(2H)$. Sum over dyadic ranges of $r_m$ to get convergence.

We conclude that
$\sum_n F(n)^2\ll_\rho Y(M^2+M\log(2Y))\ll_\rho YM^2$.
Discard targets with $F(n)<cM$ for a sufficiently small fixed
$c=c(\rho,K)>0$. Their total first moment is at most
$(X+1)cM$, leaving $\gg MY$. Cauchy-Schwarz gives $\gg_{\rho,K} X$
remaining targets. Dividing $cM$ by the per-shift multiplicity bound
and absorbing constants into the spare $\eta/2$ proves the claim.

## Exact products, and the failure of parity-preserving escape

For each resulting n and shift, $N(z_s)$ is odd and has only split
prime factors by primitivity. Choose a Gaussian prime above each such
prime once and use just that choice in all $z_s$, without changing
their norms. Then $z_s$ and $\bar z_t$ are Gaussian coprime. Set

$$
       R=K N(z_s),\quad S=K N(z_t),\quad P=K\bar z_s\bar z_t.
$$

The dynamic form is exactly $K N(z_s x+\bar z_t y)$, with minimum
positive value $K$ by Bézout. This argument produces every edge and
its terminal value at the same n. If $P_0>1$, the valuation at every
prime of $P_0$ is **exactly one** at every vertex. These primes can all
be taken larger than any preassigned constant. No sequence preserving
them modulo two can end at a positive norm.

This rules out a guarantee starting from an arbitrary such complete
graph, even with branching among all of its edges and an arbitrary
strictly decreasing complexity. It leaves open choosing another
component using the entire menu. It supplies no odd witnesses for
unexamined cells and makes no claim about the intersection of the
positive-density sets as $K$ varies.

## Simultaneous lower bound on the coefficient cost

Fix $0<\delta<1$ and take $0<\rho<\delta$ in the theorem. For a
positive proportion of the targets in **each** of these constructions,
on **every pair** of its displayed set the minimum cost $cw$ over all
positive affine pivots of the cone in Section 3 of [X229](README.md)
and all product orientations satisfies

$$
                      n^{1-\delta}< \min cw \le 6n.
$$

For the upper bound use the product of the preceding paragraph and
the reduced Bézout coefficients. For the lower bound remove the
$o(X)$ targets admitting any homogeneous pivot of cost at most
$(2X)^{1-\delta}$ anywhere on the menu, by Section 3. On the displayed
set $T\asymp X$ and $d\le X^\rho$. If $cw\le(2X)^{1-\delta}$ then
$c\le(2X)^{1-\delta}$, and the last square identity of that count gives

$$
 |e|\le cd/T+2\sqrt{cw/T}
       \ll X^{\rho-\delta}+X^{-\delta/2}=o(1).
$$

Hence the integer $e$ vanishes, a contradiction. This puts the cost
obstruction and exact termination at the same targets and on the same
growing graphs, including the successful $P_0=1$ case. The size bound
does not assume the output lands on another legal residual.
