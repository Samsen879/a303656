# Aggregate mod-15 second moments of the ordinary A303656 witnesses

Let \(r(k)\) count integer pairs \(0\le a\le b\) with \(a^2+b^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Set \(s_\lambda=3^c+5^d\) for the original label \(\lambda=(c,d)\) with \(c,d\ge0\), and \(a(n)=\sum_\lambda r(n-s_\lambda)\). Equal numerical shifts retain their separate labels, including \((1,2),(3,0)\) at \(28\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Take \(I=[1,X]\cap\mathbb Z\) or \(I=(X,2X]\cap\mathbb Z\). Write these as \((L,U]\cap\mathbb Z\) with integer cuts \(L,U\). Let \(W=U-L\) and \(N=\#\{\lambda:s_\lambda\le U\}\). Then for \(j\bmod15\)
\[
 \frac{1}{WN^2}\sum_{\substack{n\in I\\n\equiv j\ (15)}}a(n)^2
 \longrightarrow C_j^{(15)}.
\]
The convergent series, directed bounds, and support consequence below apply on both windows.

## Positive series with both local valuations

For \(h=|s-t|>0\) an even gap, its scalar canonical coefficient is \(F(h)=\sum_{m\mid h}a_m\), where
\[
 a_m=\begin{cases}1/(16m)&m\text{ odd},\\
                   0&m\equiv2\pmod4,\\3/(8m)&4\mid m .
      \end{cases}
\]
For the individual mod-\(15\) theorem the coefficient is \(F(h)\lambda_{3,j}(s,t)\lambda_{5,j}(s,t)\). The full proof of that uniform theorem is bundled as `INDIVIDUAL_INPUT.md`. The scalar agrees with the canonical version of the [unrestricted formula](https://doi.org/10.1007/s00009-021-01959-3).

For \(p=3,5\), let \(N_p(x)\) count squared-norm fibers modulo \(p\). The values are \(N_3(0)=1,\ N_3(x)=4\) for \(x\ne0\), and \(N_5(0)=9,\ N_5(x)=4\) for \(x\ne0\). Define
\[
 B_{p,j}(s,t)=\frac{N_p(j-s)N_p(j-t)-\mathbf1_{s\equiv t\equiv j\ (p)}}{p(p^2-1)},
 \qquad
 D_{p,j}(s,t)=\mathbf1_{s\equiv t\equiv j\ (p)} .
\]
With \(e=v_p(h)\) and \(S_{p,e}=\sum_{i=0}^{e}p^{-i}\), the individual formula reads exactly
\[
 S_{p,e}\lambda_{p,j}= B_{p,j}+D_{p,j}\sum_{i=2}^{e}p^{-i}.
\]
Thus \(e=1\) has no deep term. In the common norm-zero residue the base term is zero at \(3\) and \(2/3\) at \(5\), because the split prime contributes nonzero rank-one classes.

Write the divisor as \(m=q3^i5^k\) with \((q,15)=1\), and put \(A=\{0,2,3,\ldots\}\). Let \(G_{p,i,j}=B_{p,j}\) when \(i=0\) and \(D_{p,j}\) when \(i\ge2\). Factoring out \(S_{3,v_3(h)}S_{5,v_5(h)}\) from \(F(h)\) and expanding the two local sums yields the exact finite coefficient identity
\[
 F(h)\lambda_{3,j}\lambda_{5,j}
 =\sum_{\substack{m\mid h\\i,k\in A}}a_mG_{3,i,j}(s,t)G_{5,k,j}(s,t).
\]
All terms are nonnegative, and no valuation at either prime has been truncated.

For such an \(m\), let \(P_m(r,x)\) be the probability that **one** shift has residues \(r\bmod m,\ x\bmod15\) simultaneously. Compute it from one pair of exponent cycles modulo \(\operatorname{lcm}(m,15)\). The two exponents are independent under the limiting uniform label rectangle. Within a given label the two residue projections use its same exponents. Two independent labels then have joint collision weight
\[
 {\cal K}_{m,j}=\sum_{r\bmod m}\ \sum_{x,y\bmod15}
 P_m(r,x)P_m(r,y)G_{3,i,j}(x,y)G_{5,k,j}(x,y).
\]
The desired series is
\[
 C_j^{(15)}=\sum_{\substack{m=q3^i5^k\\(q,15)=1,\ i,k\in A}}a_m{\cal K}_{m,j}.
\]
The equality of the two labels' mod-\(m\) residues uses the same \(x,y\) as the local weights. For a concrete dependence check, \(s\bmod4\) depends on \(c\)'s parity, while eventual \(s\bmod5=3^c\bmod5\) determines that parity. The joint collision probability at \(4,5\) is \(1/4\), while multiplying the separate collision probabilities gives \(1/8\).

## Exact windows, equal-shift terms, and convergence

For \(\max(s,t)=b\le U\), the exact availability length is
\[
 D_I(b)=(U-b+1)_+-(L-b+1)_+ .
\]
The individual theorem on the two cuts gives \(D_I(b)F(h)\lambda_{3,j}\lambda_{5,j}\) as main term for \(s\ne t\), with per-pair absolute error \(O_\epsilon(U^{15/16+\epsilon})\). Changing the continuous cut length to the integer length costs at most one coefficient, which is absorbed in that error. The physical endpoint atom \(n=b\) remains in the exact pair count. Summing the uniform error over the labelled pairs and dividing by \(WN^2\) tends to zero when \(\epsilon<1/16\).

For each numerical shift let \(M_b=\#\{\lambda:s_\lambda=b\}\). The exact equal-shift contribution is \(\sum_b M_b^2\sum_{n\in I,\ n\equiv j\ (15)}r(n-b)^2\). At \(b=28,n=28\) it is four. If distinct labels coincide, order them by \(c<c'\), so \(d>d'\). Valuating \(3^c(3^{c'-c}-1)=5^{d'}(5^{d-d'}-1)\) at \(3\) gives \(c=O(1+\log\log U)\). For odd \(d-d'\) the valuation is zero, and for even \(d-d'\) it is \(1+v_3((d-d')/2)\) by binomial lifting. At each \(c,d,d'\) there is at most one \(c'\). Including identical labels this gives \(\sum_b M_b^2=O((\log U)^2(1+\log\log U))\). For a fixed shift, the signed equal-norm vector count is \(O(U\log U)\). To see this, write their nonzero difference as a multiple of a primitive vector \(v\) and their sum as an integer multiple of its perpendicular. The two multipliers have \(O(\sqrt U/\|v\|)\) choices each. Summing over dyadic shells of primitive directions gives \(O(U\log U)\), and zero difference costs \(O(U)\). Consequently the equal-shift contribution is \(o(WN^2)\).

The length lost by using \(W\) in place of \(D_I(b)\) is \((b-L-1)_+\le s+t\). Geometric summation gives \(\sum_\lambda s_\lambda=O(U\log U)\), and \(F(h)\ll1+\log\log U\) by the reciprocal-divisor bound. The latter follows by splitting the Euler product at \(\log(2U)\), using the usual upper Mertens bound below it and at most \(\log U/\log\log U\) large prime divisors above it. The normalized error from this replacement is \(O((1+\log\log U)/\log U)\). Thus it remains to average the labelled unequal-shift coefficients with denominator \(N^2\).

The eligible exponent region differs by \(O(\log U)\) labels from the full rectangle up to the two logarithmic upper coordinates, so \(N\asymp(\log U)^2\). At fixed \(m\) the eventual cycles give \(P_m\), since preperiods and the deleted edges have vanishing proportion. Equal numerical shifts, previously counted separately, have a vanishing pair proportion. If \(m=3^i u\) with \(3\nmid u\), let \(\ell(u)=\operatorname{ord}_u(3)\), with \(\ell(1)=1\). Fixing the second label and the first label's exponent of \(5\) forces the first label's exponent of \(3\) into at most one class modulo \(\ell(u)\). This bounds the finite normalized collision probability by \(1/\ell(u)+O(1/\log U)\) uniformly in \(m\), and gives \(\sum_x P_m(r,x)\le1/\ell(u)\) in the limit. The positive coefficients are bounded by the convergent envelope \(\sum_m a_m/\ell(u)\) described below. Between a fixed cutoff \(T\) and \(U^\eta\), the finite pair tail is at most its corresponding envelope tail plus \(O(\eta)+o(1)\), by the harmonic sum. Beyond \(U^\eta\), only divisors of nonzero gaps remain, with weight \(O(\tau(h)U^{-\eta})=O_\eta(U^{-\eta/2})\). Let \(U\) tend to infinity, then \(\eta\) to zero and \(T\) to infinity. This proves both physical-window limits.

## Directed caps with the existing order cutoff

Use prefix cutoff \(4096\) on \(m\). For each \(m\) take cycles modulo \(\operatorname{lcm}(m,15)\), grouping the \(3\)-powers by their mod-\(5\) residue and the \(5\)-powers by their mod-\(3\) residue. Within a group each projection mod \(m\) occurs at most once, since the other prime coordinate is eventually zero. Fold the cyclic convolutions in base \(2^{16}\) without carries. The resulting counts give \(P_m\) exactly. The eventual mod-\(15\) shift classes are the eight residues prime to \(15\), each with probability \(1/8\).

For a tail term, let \(K(x,y)=G_{3,i,j}(x,y)G_{5,k,j}(x,y)\) on these eight shift classes. The verifier checks
\[
 K(x,y)\le \frac{A(x)+A(y)}2,\qquad
 A(x)=K(x,x)+\frac1{90}\mathbf1_{i=k=0,\ x\equiv j\ (15)} .
\]
Therefore \({\cal K}_{m,j}\le\ell(u)^{-1}\sum_x A(x)/8\). Maximizing the latter factor over the two possibilities \(k=0,k\ge2\) gives the following multipliers for the \(3\)-free and deep-\(3\) tails.

| Represented class \(j\) | \(i=0\) | \(i\ge2\) |
|---|---:|---:|
| \(3\mid j,\ 5\mid j\) | \(4/45\) | \(0\) |
| \(3\mid j,\ 5\nmid j\) | \(8/45\) | \(0\) |
| \(3\nmid j,\ 5\mid j\) | \(2/45\) | \(1/15\) |
| \(3\nmid j,\ 5\nmid j\) | \(13/144\) | \(2/15\) |

Let \(E=\sum_{3\nmid u}a_u/\ell(u)\). The bundled exact order replay computes a directed bound \(E^+\) from orders through \(16384\), smooth-prime cutoff \(177147\), and the public high-order unweighted bound \(3773/122880\). For each order \(n\), reciprocal divisors of the smooth part of \(3^n-1\) are assigned to their exact orders by proper-divisor subtraction. If the residual integer has at most \(k\) prime factors above \(P=177147\), the extra reciprocal-divisor mass is at most \(k/(P-k)\) times the smooth mass. The two-adic weighted divisor sum is at most \(1/8\) of the unweighted sum on every dyadic high-order product. Thus the weighted addition to the two upward-rounded low-order sums is \(3773/(8\cdot122880)\). This gives convergence as well as a directed upper bound. [Public dyadic order-envelope proof](https://github.com/Samsen879/a303656/pull/2743/files)

The full deep-\(3\) envelope is \(E/6\), from \(\sum_{i\ge2}3^{-i}=1/6\). Subtracting the respective exact envelope prefixes through \(4096\) gives the directed tails \(T_b^+<0.006367272589,\ T_d^+<0.002123243441\). These envelopes include every power of \(5\), which is valid for the subset of terms retained in the expansion. Applying the two table multipliers gives the following outward-rounded intervals. The upper and lower endpoints are the actual inputs to the allocation certificate.

| \(j\bmod15\) | Lower | Upper |
|---:|---:|---:|
| 0 | 0.011784392 | 0.012350373 |
| 1 | 0.008552259 | 0.009410183 |
| 2 | 0.008576071 | 0.009433994 |
| 3 | 0.020879983 | 0.022011943 |
| 4 | 0.008552740 | 0.009410664 |
| 5 | 0.004834122 | 0.005258662 |
| 6 | 0.020879455 | 0.022011415 |
| 7 | 0.008553479 | 0.009411402 |
| 8 | 0.008576388 | 0.009434312 |
| 9 | 0.020879454 | 0.022011414 |
| 10 | 0.004820919 | 0.005245460 |
| 11 | 0.008576478 | 0.009434401 |
| 12 | 0.020879981 | 0.022011941 |
| 13 | 0.008553162 | 0.009411085 |
| 14 | 0.008575996 | 0.009433919 |

## Consequence for the mod-60 estimator

Write \(\mu=\pi/8\), and take the limiting normalized first moments \(m_r=\mu f_r\), with \(f_r\) from the actual mod-\(60\) norm counts averaged over the \(4\times2\) eventual exponent states. For any subsequential limiting second-moment vector \(z_r\), the class capacity \(1/60\) and Cauchy–Schwarz give \(z_r\ge60m_r^2\) and a support lower bound \(\sum_{r\bmod60}m_r^2/z_r\). Bounded total second moment allows taking a subsequence along the support liminf. Each mod-\(15\) interval constrains \(\sum_{r\equiv j\ (15)}z_r\), a sum of four coordinates. Use the existing directed mod-\(6\), mod-\(3\), whole-parity, and total bounds on the same vector. In particular the mod-\(3\) sum from five mod-\(15\) groups agrees with that from two mod-\(6\) groups. The proof never treats these two sets of sums as independent budgets.

Using the mod-\(15\) intervals alone, the relaxed optimum is in \([0.8708484949,0.8708484950]\), by minimizing in each of the fifteen groups. The coordinate assignment is \(z_r=\mu^2\max(60 f_r^2,\lambda f_r)\) with \(\lambda\) chosen to exhaust the group cap. This follows by a convex tangent at the shared free-coordinate slope and one-sided tangents on the floors.

With all the earlier caps included, the relaxed optimum is in
\[
 [0.8848644002,\ 0.8848644034].
\]
For the lower endpoint, take the nonnegative rational multipliers \(u_A\) in the verifier, with \(A\) running over the stated residue groups and \(U_A\) their upper caps. Put \(b_r=\mu_{\rm lo}^2 f_r^2\) for a rational lower enclosure \(\mu_{\rm lo}^2\le\mu^2\), and let \(\beta_r=\sum_{A\ni r}u_A\). Every feasible vector gives objective at least
\[
 -\sum_A u_A U_A+
 \sum_r\inf_{z\ge60b_r}\left(\frac{b_r}{z}+\beta_r z\right).
\]
The infimum is at the floor if \(\beta_r(60b_r)^2\ge b_r\), and otherwise equals \(2\sqrt{b_r\beta_r}\). The verifier rounds each square root down by integer arithmetic. For the upper endpoint on this optimization, the bundled candidate vector is rational, satisfies all the stated upper and lower intervals, and is checked against the upper \(\pi^2/64\) enclosure for each floor and the objective. The candidate and multipliers merely supply feasible certificates, so the precision of their search plays no role. Both \(\pi\) enclosures come from alternating sums for \(\arctan(1/2)+\arctan(1/3)=\pi/4\).

Consequently the asymptotic support liminf on both windows is at least **88.48644002%**, about 0.566375 percentage points above the previous joint mod-\(6\) certificate. The narrow interval concerns the optimum of the relaxation with the displayed directed intervals. The individual \(C_j^{(15)}\) retain their wider intervals, and the support consequence has no numerical onset.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The same standard-library entry point checks the full individual coefficient identity at high valuations, exact availability on the integer cut \((26,53]\), and all four ordered pairs of the shift-\(28\) labels at the endpoint. It compares direct labelled sums with divisor-residue regrouping and with the separate multiplicity-square term. The earlier order and allocation inputs are bundled unchanged.
