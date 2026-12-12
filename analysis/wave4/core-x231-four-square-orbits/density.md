# Many exact mixed powers on the obstructed spheres

Here we show that the height obstruction has substantial scope even when many pins are known to exist. All counts use actual signed integer points, including zero residual when applicable. No distribution theorem for the powers is required.

Put $L=\log X$ for large $X$. Write $r_2(R)$ for the number of ordered signed representations by two squares, with values 0 on negative arguments and 1 at zero. For $X\le n\le2X$ let

$$
P(n)=\sum_{j,k\ge0} r_2(n-9^j-25^k).
$$

Only $O(L)$ indices in each direction can contribute. We will use the bounds

$$
\sum_{X\le n\le2X} P(n)^2\ll XL^4,\qquad
\sum_{X\le n\le2X}\sum_{j,k\ge0} r_2(n-9^j-25^k)^2\ll XL^3.
$$

## A two-point count

For $z,w\in\mathbb Z^2$ of squared lengths at most $2X$, the number with $|z|^2-|w|^2=h\ne0$ is $\ll X\sum_{d\mid |h|}1/d$. At $h=0$ it is $\ll XL$.

Indeed $z=w$ contributes only $O(X)$ at zero. Otherwise write $z-w=d v$ with $v$ primitive, $d>0$. Then $d\mid h$, $d\ll\sqrt X$ and $v\cdot(z+w)=h/d$. For $r=\|v\|_\infty\ll\sqrt X/d$ there are $O(r)$ choices for $v$. The line of possible sums contains $O(1+\sqrt X/r)$ points within the length bound by the primitive step perpendicular to $v$. Each sum and difference give at most one pair. Summing in $r$ gives $O(X/d)$, proving both assertions. The zero estimate immediately gives the second displayed moment by summing the individual shifts.

For the bound on the sum of squares, expand $P(n)^2$ and set $h=9^j+25^k-9^{j'}-25^{k'}$, swapping $z,w$ if necessary. At most $O(L^3)$ quadruples have $h=0$, since any three indices determine the fourth. Their total contribution is $O(XL^4)$.

For $h\ne0$, write each divisor of $|h|$ as $3^a q$ with $3\nmid q$. For fixed $k,j',k'$ the congruence $q\mid h$ allows at most $1+O(L/\operatorname{ord}_q(9))$ choices for $j$, since all solutions coincide modulo the order. Take order one for $q=1$. Dropping the power-of-three condition and summing its geometric weight, the nonzero contribution is bounded by a constant times

$$
XL^3\sum_{\substack{q\le4X\\3\nmid q}}
   \frac{1}{q}\left(1+\frac L{\operatorname{ord}_q(9)}\right).
$$

The sum of $1/(q\operatorname{ord}_q(9))$ converges. For an elementary proof, all $q$ of order at most $T$ divide $M_T=\prod_{i\le T}(9^i-1)$, with $\log M_T=O(T^2)$. Their reciprocal sum is at most $\prod_{p\mid M_T}(1-1/p)^{-1}$. Primes above $B=(2T)^2$ contribute a bounded factor since their count is $O(T^2)$. For the remaining primes, take $s=1+1/\log B$. Then

$$
\sum_{p\le B}1/p\le \exp(1)\sum_{p\le B} p^{-s}
\le \exp(1)\log\left(\sum_{m\ge1}m^{-s}\right)
\le \exp(1)\log(1+\log B)
$$

by expanding the finite Euler product and using an integral bound. The whole product is thus at most a fixed power of $1+\log(2T)$ times an absolute constant. Grouping by dyadic order proves convergence. This gives the first displayed bound.

## Keeping the progression and many distinct pairs

Restrict $j$ and $k$ to the upper halves of the integer intervals $[1,\lfloor\log_9(X/8)\rfloor]$ and $[1,\lfloor\log_{25}(X/8)\rfloor]$ respectively. Let $Q(n)$ count the resulting points. Take $\sqrt X\le a\le1.1\sqrt X$ with $a\equiv1\bmod4$ and $\sqrt X/4\le b\le\sqrt X/2$ with $b\equiv2\bmod4$. Every such point gives $n\in[X,2X]$ congruent to 7 modulo 8. Thus the sum of $Q(n)$ on that progression in the interval is $\gg XL^2$.

Discard targets with $Q(n)<cL^2$ for a sufficiently small constant $c>0$. The remaining sum is still $\gg XL^2$, so Cauchy-Schwarz and the first bound give $\gg X$ remaining targets. For $G(n)=\prod_{p\mid n,\ p>2}(1+C/p)$ from [the counting estimate](counting.md), expanding over squarefree divisors gives

$$
\sum_{n\le2X} G(n)\le 2X \prod_{p>2}(1+C/p^2)\ll X .
$$

Hence on discarding sufficiently large constant multiples of the three average bounds, we retain $\gg X$ targets satisfying simultaneously

$$
Q(n)\gg L^2,\quad P(n)\ll L^2,\quad
\sum_{j,k} r_2(n-9^j-25^k)^2\ll L^3,\quad G(n)\ll1.
$$

A second application of Cauchy-Schwarz at each retained $n$ gives $\gg L$ distinct pairs in the restricted ranges with positive representation count. Both indices are comparable to $L$ and both powers are at most $X/8$, so these witnesses have positive residual. At all these same targets the fraction of primitive starts reaching any even-even hit, with **unrestricted** physical exponents, is $\ll H^2 L^2/n$ by the fixed-sphere count.

This argument produces positive density in the stated sense of a lower bound in every sufficiently large dyadic interval. It does not select the pairs at an arbitrary prescribed member of the progression.
