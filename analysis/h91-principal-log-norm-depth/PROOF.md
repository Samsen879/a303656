# Representative-invariant principal logs and relative norm depths in H91

Extends #2575. The stated identity is a matched split-place identity for units with nonzero principal logarithms. The control replay here verifies the norm depths, not a census over the literal full blocks. Nothing excludes these classes at the original common-depth cap.

### Fixed-unit rank and norm

At a matched split prime, let $v=G_0$, let $\alpha_1,\alpha_2$ be the complementary reciprocal roots, and use $h=p-1$. Write $L_0=\log_p(v^h)$ and $L_i=\log_p(\alpha_i^h)$. The two independent reciprocal flips fix $v$ and independently negate $L_1,L_2$. The resulting four rows $(L_0,\pm L_1,\pm L_2)$ have a minor $4L_0L_1L_2$ and Smith valuations $v_p(L_0),v_p(L_1),v_p(L_2)$. These valuations specify the multiset, up to sorting. A common adjustment of either spectral representative across the orbit subtracts a multiple of the physical column and preserves these invariants. A correction made only at one selected embedding remains possible.

For the second restriction, set $e=\min(v_p(L_1),v_p(L_2))$ and use the original trace ring $R=\mathbb Z[T]/(T^2+356T+49284)$. Define
$
J_{m,n}=\operatorname{Nm}_R\!\big(D_{mh}(T)-D_{nh}(-356-T)\big).
$
The identity $\operatorname{tr}(U)-\operatorname{tr}(V)=(U-V)(U-V^{-1})/U$ gives $v_p(J_{m,n})$ as the sum of the depths of $mL_1\pm nL_2$ and $mL_2\pm nL_1$. For $(m,n)=(5,11),(25,11)$, the eight slopes are distinct modulo any $p>1250$. The vector $(L_1,L_2)/p^e$ is nonzero modulo $p$, so at most one of the eight forms can vanish there. Thus
$
v_p(J_{5,11}J_{25,11})=7e+\max_{\text{eight comparisons}}\{\text{depth}\}.
$
This counts actual fixed-unit comparisons through all depths. A norm alone does not identify the exceptional orientation. If the physical depth is smaller than $e$, the threshold in this theorem is still $e$.

In either literal full block, $N=9d=\operatorname{ord}_p(G_0)\mid p-1$, so $p\nmid N$. For the prior canonical-read ratio, the depth for unequal representatives is $e_v+v_p(a_r-a_q)$. It is exactly $e_v$ for unequal least digits because both lie in $[0,p-1]$.

### Exact native controls

Both native primes have physical signed depth one. The three fixed principal depths are one at each prime.

| Native prime | Normalized rank minor modulo $p$ | Depths of the two literal fold norms |
|---|---:|---:|
| $8566145281$ | $6698533051$ | $4,4$ |
| $67763063787851521$ | $62522274622220239$ | $4,4$ |

At each prime, an auxiliary fixed fold with $n=1$ gives comparison depths $(2,1,1,1)$ and norm depth exactly five. This checks that a single deeper comparison can occur. The native raw spectral orders differ from those in the literal full blocks. The nine positives, 47 negative gates, and literal $e=73$ replayed. **$H_B$ remains unknown.**



Replay: `python3 -I -B native.py --emit | python3 -I -B increment.py`.
