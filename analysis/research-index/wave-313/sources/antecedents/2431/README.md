# Sum all terminal smooth bands with the actual endpoint width

Frozen base 21ca85cc4eb2058ea165ceedabeb60425532a54d. This statement is independent of the still-unverified initial smooth bulk combination. The main claim is a uniform endpoint-width estimate and thus a terminal-tail payment, not a pointwise bound for all intermediate bands.

For fixed smooth even frequency multiplier supported away from zero, sum its dyadic rescalings. On each original determinant-24 row and each live endpoint Y, any of the bands with physical width
$$
B_Y(K)=\sqrt{q(Y-a_g(q))}/K+q/K^2\le B
$$
can be selected, with $X^{1/4}\le B\le H$ in the range of the inherited absolute-Brun short-interval estimate #2353. The sum of absolute block contributions at this endpoint is $O(B/\log v)$. Apply to each native phase separately and keep the signed atom at each literal endpoint outside the band sum. Constants may depend on the fixed smooth multiplier. Taking the upper-endpoint width cutoff pays both endpoints on that row. For sufficiently large $K\gg (X/H)(\log X)^2$ all rows of the fixed native q band pass with $B=H/(\log X)^2$.

For the explicit band $K\asymp X^{11/50}$ and depth $Y-a_g(q)\asymp X^{153/200}$ in the original compact q band, the two terms of the width are $O(X^{53/80})$ and $O(X^{14/25})$. Thus both phases satisfy the indicated pointwise $O(HX^{-1/240}/\log v)$ at $H=CX^{2/3}$. These modes are above the inherited low-conductor threshold, by the actual conductor bound. The still-wide intermediate endpoint layers are not claimed.

## Proof


For a native row, write $m=a_g(q)+qx^2$, $R_Y=Y-a_g(q)$, and $F_Y=\sqrt{R_Y/q}$ at a live endpoint $Y\in\{Z,Z+H\}$. Define
$
B_Y(K)=\frac{\sqrt{qR_Y}}{K}+\frac{q}{K^2}.
$
Let $\chi$ be even, smooth, and supported away from zero. The exact band contribution of the disk at $Y$, after Poisson summation and recombination of all original Brun divisors, uses the kernel
$
P(K(x+F_Y))-P(K(x-F_Y)),\qquad P'=\check\chi.
$
Here $P$ is Schwartz and $P(0)=0$, since $\check\chi$ is even and has integral zero. A disk below its turning threshold contributes zero. The known sharp endpoint-atom correction remains separate.

For any dyadic sequence $K_j=2^jK_0$,
$
\sum_{j\ge J}|P(K_j t)|\ll_N(1+K_J|t|)^{-N}.
$
For $K_j|t|\le1$, sum the geometric bound $O(K_j|t|)$. For larger arguments, use Schwartz decay. The sum is zero at $t=0$.

Now, with $z=||x|-F_Y|$, the exact physical identity gives
$
|m-Y|\le q(2F_Yz+z^2)
       \le B_Y(K)\bigl(2Kz+(Kz)^2\bigr).
$
Fix $X^{1/4}\le B\le H$. On each row, the bands with $B_Y(K_j)\le B$ form a tail. Starting at its first band and applying the preceding dyadic bound gives decay $O_N((1+|m-Y|/B)^{-N})$ for their **absolute sum**. Summing over the actual matrices in either phase and using the original absolute-Brun short-interval bound gives
$
\sum_j\sum_q
  \left|\text{selected endpoint band on block }q\right|
\ll \frac{B}{\log v}.
$
The estimate also holds for arbitrary subsets of those bands. The physical sum uses the original signed weight before taking absolute values. Near $Y$, apply the short-interval bound on dyadic shells in $|m-Y|$. Outside $m\asymp X$, rapid decay and the divisor bound give a negligible tail. Applying the bound at both endpoints pays a whole paired row whenever the upper endpoint meets the width test. [Original absolute-Brun short-interval bound](https://github.com/Samsen879/a303656/pull/2353/files), [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).

The low-effective-conductor subtraction is also summable across the entire dyadic partition. The needed refinement of the earlier sine-sum estimate is
$
\sum_j\left|\sum_{t\ge1}\frac{\chi(t/T_j)}t\sin(2\pi t\theta)\right|\ll_\chi1,
\qquad T_j=2^jT_0.
$
A band is bounded by $O(\min(T_j\|\theta\|,(T_j\|\theta\|)^{-1}))$ using the sine bound and geometric summation with partial summation, respectively. At integral $\theta$ it vanishes. In the real-phase Q4 expansion, Möbius removal of coprimality only rescales $T_0$. Thus the earlier bound $B_*(\log X)^{18}$ for effective conductors $c\le B_*$ holds in dyadic-band and $q$-block $\ell^1$, with no extra factor for the number of bands. This argument also gives a uniform finite-truncation bound.


The standalone `replay.py` has two genuine phase controls with literal split divisor 65 and the same matrix height alternately counted at the upper endpoint and excluded at the lower endpoint.
