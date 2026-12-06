# Weighted hexagon capacity for the joint order of two integers

The **$1.967$ Jensen bound** passes both frozen replays. It gives a physical-moment whole-window ceiling of **$8.8580348295401756\%$**. A separate weighted-hexagon argument gives a stronger common-order coefficient of **$1.818$**. Its two frozen replays also pass, giving a physical-moment ceiling of **$8.7562214522717250\%$**.

| Exact payment or numerator | $1.967$ Jensen | $1.818$ hexagon |
|---|---:|---:|
| Nonzero-displacement bound before the maximum-order credit, $10^{-24}$ units | 519331355844550462 | 503610246420658671 |
| Maximum-order credit, rounded down | 2946847237837954 | 2783566399380387 |
| Net nonzero-displacement payment | 516384508606712508 | 500826680021278284 |
| Complete omitted-tail payment | 548462800278157636 | 532904971692723412 |
| Safe whole-window numerator, denominator $10^{18}$ | 88612466018040787 | **87594332245356281** |
| Physical whole-window numerator, denominator $10^{18}$ | 88580348295401756 | **87562214522717250** |

Both bounds apply to every real $X\ge 2^{2^{30}}$. They preserve the original head, full $Q,Q_I$, both endpoints $X-\sigma,2X-\sigma$ with the original label multiplicities, and the actual integer denominator $\lfloor2X\rfloor-\lfloor X\rfloor$. The signed tail, all mixed cofactors and high powers, and the other three complete-tail payments remain covered by the frozen certificate.

### Jensen and rectangle rounding

For multiplicatively independent integers $u,v>1$, write $A=\log u,\ B=\log v$. The logarithm of a nonzero Vandermonde difference after removal of its common monomial is at most
$
\Psi(x,y)=\max\{x_++y_+,(-x)_++(-y)_+\}
         =\tfrac12(|x|+|y|+|x+y|).
$
Here $x,y$ are the two log-coordinate differences. The expression is convex and 1-Lipschitz in the $\ell^1$ distance. The removed monomial is a unit at every $p\nmid uv$.

For the rectangle, use $R=\sqrt{3sAB}$ and $I=\lceil R/A\rceil,\ J=\lceil R/B\rceil$. Add independent uniform single-cell perturbations to both endpoints of each difference. The two perturbation means cancel conditional on the lattice endpoints, so Jensen bounds the lattice average by the continuous average on side lengths $IA,JB$. Shrinking these lengths to $R,R$ costs at most $(A+B)/3$ in the average, since the mean absolute difference of two independent $[0,1]$ uniforms is $1/3$. The equal-side average is $17R/30$. The collision ratio is at most $3s/2$, giving the checked bound
$
\sum_{\substack{p\nmid uv\\|\langle u,v\rangle\bmod p|\le s}}\log p
\le \frac{17}{20}\sqrt{3AB}\,s^{3/2}+\frac{A+B}{2}s .
$
The replay checks $1.967$ by a directed rational square comparison at $s=27225=165^2$.

### New weighted-hexagon capacity

For every $s\ge1$, put $r=\sqrt{sAB}$ and
$
K_r=\{(x,y): |x|,\ |y|,\ |x+y|\le r\}.
$
Its area is $3r^2$. For any shift of the $A\times B$ cell lattice, give each cell weight $w_i$ equal to its intersection area with $K_r$, divided by $AB$. Thus $0\le w_i\le1$ and $W=\sum_iw_i=3s$. Use the associated lattice indices as exponent pairs, translating all indices if needed to make them nonnegative.

For a prime whose joint order is at most $s$, group the weights by the residues of the corresponding monomials. The ordered, distinct-pair contribution to its normalized Vandermonde valuation is at least
$
\sum_c W_c^2-\sum_iw_i^2\ \ge\ W^2/s-W=6s .
$
The logarithmic sum is at most $W^2$ times the mean quantized $\Psi$. This works with real cell weights because the argument sums the valuations of individual integer differences with nonnegative weights.

For two independent uniform points of $K_r$, the three coordinates $x,y,x+y$ have the same marginal density $(2r-|z|)/(3r^2)$ on $[-r,r]$. Their mean absolute pair difference is $82r/135$. At $r=1$, this follows from $F(z)=1/2+(4z-z^2)/6$ for $0\le z\le1$ and the identity $2\int F(1-F)$ for the mean absolute difference. Thus the continuous mean of $\Psi$ is $41r/45$.

Now average over a **common random grid shift for both endpoints**. Each coordinate’s rounded difference is unbiased and preserves its sign, with zero allowed. Its expected absolute value is therefore exact. For the sum coordinate only, the rounding error has conditional mean zero and absolute value at most $D=A+B$. If its continuous difference is $z$, the chord bound for absolute value gives excess at most $(D-|z|)_+$. The density of that difference is at most $2/(3r)$, by convolution of the marginal with its reflection. Including the factor $1/2$ in $\Psi$, the entire rounding loss is at most $D^2/(3r)$.

Combining the valuation and logarithmic bounds proves the reusable capacity
$
\boxed{\displaystyle
\sum_{\substack{p\nmid uv\\|\langle u,v\rangle\bmod p|\le s}}\log p
\le \frac{41}{30}\sqrt{AB}\,s^{3/2}
    +\frac{(A+B)^2}{2\sqrt{AB}}\,s^{1/2}.}
$
For $u=3,v=5$ and $s\ge27225$, the replay verifies $1.818\,s^{3/2}$ using outward rational bounds for the logs. This changes both the leading coefficient and the order of the rounding loss.



### Reproduce

Use exact frozen maximum-order driver from [#2556](https://github.com/Samsen879/a303656/pull/2556), head `cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c`. The same byte-pinned upstream directories and drivers as the [#2558 replay](https://github.com/Samsen879/a303656/pull/2558) are required. With all replicated under the prescribed relative paths, run `python3 -I -B a303656-stage-L20-ranked/replay_L20_hexagon.py . full jensen` and `python3 -I -B a303656-stage-L20-ranked/replay_L20_hexagon.py . full hex` from the parent directory. Both commands retain the original head payment `224201585006408+2` exactly. Neither output is a percentage of the conjecture proved.

