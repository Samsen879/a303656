# Four nonrational stationary pairs in the original Q4 reflection phases

Exact finite-arithmetic follow-up to #2551. This certificate is about the original (m=18), (p=1009) phase addresses, not the common stalk or the complete reflection spectrum.

Take $\theta^2=11$ over $\mathbb F_{1009}$. For each of the original scales (d=1,11) and each sign, there is a critical point at $Z=d(1+\theta)$ and its distinct conjugate. Write $X_i=Z+d a_i$, $\beta=303/w$, and use the actual field coefficients and roots in the replay. It checks $r_i^2=\beta X_i$ on every nonzero row and

$$2\sum_i g_i r_i=-1,\qquad \sum_i g_i r_i/X_i=0,\qquad \sum_i g_i r_i/X_i^2\ne0.$$

Consequently these are nondegenerate stationary pairs from the exact finite-field equations. They cannot be among the rational-address sources from #2551. Radicands at every row are nonzero because their $\theta$-coordinate is nonzero. At the zero-coefficient row indexed by 5, the normalized radicand has norm 76, a nonsquare in the base field. It is thus nonsquare over the quadratic field, so quadratic Frobenius negates either choice of its square root even while fixing (Z) and the listed active roots. This is an explicit obstruction to assuming quadratic Frobenius fixes every geometric row label. The computed counts (M/2) are the two equal halves of the finite row-label count, not an asserted complete spectrum.

| Physical phase | (M/2) at each indicated geometric point |
|---:|---:|
| 812 | 11501279977342425366528 |
| 197 | 155267279694122742448128 |
| 860 | 11501279977342425366528 |
| 149 | 155267279694122742448128 |

Replay: `python3 -I -B quadratic.py`. No conclusion is drawn about the actual common-stalk rank, existence of a rank-three member, or the critical short-window lower bound.
