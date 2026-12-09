# CORE-X40: Period bounds for support-exact Gaussian Gram tests

**Status:** Proved restriction on a specified test for A303656. The conjecture remains open.

Let $n>1$. For each pair $c,d\ge 0$ with $S=3^c+5^d\le n$, set $R=n-S$. A physical row is $(c,d,a,b)$ with $a,b\ge0$ and $a^2+b^2\le R$. A true row has equality.

At each target, allow a nonnegative real row weight $W_n(c,d,a,b)$ that factors on physical rows through $(c,d,a\bmod M(n),b\bmod M(n))$, with $M(n)$ a positive integer. The weight and period may depend arbitrarily on the target. Require every row of positive weight to be true. This covers sums of squared Gram entries between features depending on the indicated residues and nonnegative functions of several modular collisions with a shared coordinate period. For several moduli one can take their least common multiple. Wedge clipping is included in the domain.

## Pointwise restriction

If a row has positive weight, then $a,b<M(n)$, so $R\le 2(M(n)-1)^2$. If $a\ge M(n)$, then $(a-M(n),b)$ lies in the same wedge, has the same weight, and has strictly smaller norm. This contradicts support exactness. The argument for $b$ is identical. With two separate coordinate periods $M_a,M_b$, the bound is $(M_a-1)^2+(M_b-1)^2$. The common-period bound is sharp for arbitrary residue weights. At residual $2(M-1)^2$, the residue pair $(M-1,M-1)$ contains exactly one physical row, which is true, since $2M-1>\sqrt{2}(M-1)$.

## Counting targets over the full legal menu

Let $X\ge2$ and $1\le H\le X/2$. Suppose $2(M(n)-1)^2\le H$ on $[X,2X]$. If the test is positive, some legal sum $S=3^c+5^d$ lies in $[n-H,n]$. In particular $X/2\le S\le2X$. Designate its larger power as $A$, breaking a tie arbitrarily. Then $X/4\le A\le2X$. Each base contributes at most two powers in this range, since the endpoint ratio is eight and the square of either base exceeds eight.

For each of these at most four dominant powers $A$, all smaller powers $B\le H$ contribute only targets in $[A,A+2H]$. Each remaining power $B>H$ contributes the interval $[A+B,A+B+H]$. For fixed $A$ the power $B$ is from the other base, so there are at most $1+\log_3(2X/H)$ such powers. Thus all positive targets lie in at most $4(2+\log_3(2X/H))$ intervals of length at most $2H$. In any residue class modulo a fixed $q$ this gives at most
$$
4(2+\log_3(2X/H))(2H/q+1)
$$
positive targets. In particular, if $M(n)=o(\sqrt n)$, positivity has relative density zero in every fixed progression. On a dyadic block choose $H$ as the maximum of $1$ and the largest $2(M(n)-1)^2$ on the block. Then $H/X\to0$, $(H/X)\log(X/H)\to0$, and the rounding contribution divided by the block size is $O_q(\log X/X)$. Summing over dyadic blocks gives the density claim.

There is also a fixed-constant exclusion. On any $[X,2X]$ with $X\ge1024$ and $M(n)\le\sqrt n/64$ throughout, take $H=X/1024$. Since $2048<3^7$, at most 36 intervals of length at most $X/512$ suffice. After clipping and merging, their complement contains an interval of length at least $(1-36/512)X/37>X/50$. Throughout that interval the test vanishes, with all legal shifts included. Every fixed progression has members in the gap for sufficiently large $X$. The gap also contains a represented target for sufficiently large $X$. The explicit family $n=2+4t^2$ has spacing $O(\sqrt X)$ near $[X,2X]$ and representation $(2t,0,0,0)$. More generally if a residue class contains one represented integer, fixing three variables from that representation and increasing the remaining square coordinate in steps of $q$ gives represented members of the same class with spacing $O_q(\sqrt X)$ near the block.

The support assumption applies to the final row weight after any internal Gram cancellations. Signed corrections between distinct rows, exact coordinate-dependent information, and nonlocal aggregate minorants can fall outside this class.
