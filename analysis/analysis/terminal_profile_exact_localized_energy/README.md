# Exact finite-profile zero-cap allocation and localized barriers

A reusable terminal-zero replacement test from exact conditional means and omitted energy. The results below separate the existing eight-row global scalar obstruction, the refined parent-cap and worst-slice obstructions, and a sharper criterion for a possible strict slice-71 improvement. The terminal and actual-integer exception bounds are unchanged.

**A finite profile and a scalar tail-energy budget give an exact replacement test for the terminal zero bound. At the eight-row #1529 modulus, that test cannot improve the published global bound using those inputs alone.** The obstruction persists after removing all split-prime coordinates. It does not cover a calculation that retains the separate selector-cell caps or the omitted profiles themselves.

## Sharp finite-profile replacement test

Use #208’s full-label normalization \(G_X=V_X/\pi\), including label multiplicities and the zero remainder. On Haar target space, write \(\mathcal F_q=\sigma(n\bmod q)\). The native eventual exponent law and the Gaussian norm law both push forward under reduction, so \(H_q=\mathbb E[H\mid\mathcal F_q]\). In particular, projection is along **divisibility**, with the same joint exponent law at every modulus. The #212 split-coordinate result gives \(\{H=0\}=\{H^-=0\}\) up to null sets, where \(H^-=\mathbb E[H\mid\text{all nonsplit coordinates}]\). For a nonsplit modulus \(q\), \(H_q\) is also the projection of \(H^-\). [#208 definition and convergence](https://raw.githubusercontent.com/Samsen879/a303656/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) · [#212 split-coordinate zero-event argument](https://github.com/Samsen879/a303656/pull/212/files)

On a finite atom of mass \(w\), let \(h\) be the finite-profile value and \(z\) the conditional terminal zero probability. If \(h>0\), conditional Cauchy–Schwarz gives the exact minimum energy cost
\[
\mathbb E[(H^--h)^2\mid\text{atom}]
\ \ge\ h^2\frac{z}{1-z}.
\]
Equality is attained by putting the remaining mass at \(h/(1-z)\). An atom with \(h=0\) is entirely zero. Thus, given the finite profile and only a scalar omitted-energy budget \(D\), the sharp replacement bound is
\[
\max\sum_a w_a z_a
\quad\text{subject to}\quad
\sum_{a:h_a>0} w_a h_a^2\frac{z_a}{1-z_a}\le D.
\]
The minimizing energy allocation for any proposed zero mass uses \(z_a=(1-h_a/t)_+\) at positive atoms, for one threshold \(t\). This follows by equating the marginal cost \(h_a^2/(1-z_a)^2\). Sorting the \(h_a\) values gives the breakpoints, so a proposed rational exception cap can be tested with rational arithmetic. If genuine parent-cell zero caps are also available, add their linear constraints. Within each parent the same calculation uses a threshold capped by that parent’s constraint.

There is also a direct low-profile residual bound. On a fixed \(q\)-measurable set \(\mathcal R\) of mass \(\rho\), put \(D_{\mathcal R}=\mathbb E[1_{\mathcal R}(H^--H_q)^2]\). For \(\tau>0\),
\[
\Pr(H=0\mid\mathcal R)
\le \Pr(H_q\le\tau\mid\mathcal R)+D_{\mathcal R}/(\rho\tau^2).
\]
The allocation test above is sharper when the whole finite histogram is available. Either bound can replace the exception budget on the same event. For fixed residue sets, #208’s full-profile convergence and the closed-set upper bound for zero transfer the resulting terminal bound to actual integers.

## Exact obstruction at the #1529 projection modulus

Let \(q\) be a nonsplit modulus divisible by 216 and omitting both 23 and 67. This includes the modulus of the original five physical rows together with the three projected rows \(43,127,271\). [#1529 physical projection and exception cap](https://raw.githubusercontent.com/Samsen879/a303656/1fa400d96d89b790b94dd7f02e480e4f343fab64/analysis/crt-three-row-all-physical-addresses/README.md)

The exact mod-216 profile has the following histogram.

| \(H_{216}\) | Number of classes |
|---:|---:|
| \(7/12\) | 36 |
| \(5/6\) | 72 |
| \(13/12\) | 36 |
| \(4/3\) | 72 |

Let \(A=\{H_{216}=7/12\}\), of mass \(1/6\), and put \(\epsilon=224202027299178/10^{18}\). Even if the full table \(H_q\) is known, the scalar energy needed to accommodate zero mass \(\epsilon\) is at most
\[
\frac{\epsilon(7/12)^2}{1-6\epsilon}
=\frac{1830983222943287}{23967714908068918368}
\approx 0.00007639373340204711.
\]
Here is why the estimate holds for every refinement. For a nonnegative finite profile of conditional mean \(m\), the energy needed to allocate conditional zero probability \(p\) is at most \(m^2p/(1-p)\). At the optimal threshold \(t\), let \(u\) be the mass of active atoms, including any zero atoms. Then \(t\le m/(1-p)\) and the active first moment is \(t(u-p)\). By Cauchy–Schwarz the energy is at most \(t^2p(u-p)/u\le m^2p/(1-p)\). Apply this on \(A\) with \(m=7/12\) and \(p=6\epsilon\). If there are already forced zeros outside \(A\), reduce the allocation on \(A\) accordingly. If forced zeros already exhaust the budget, they need no energy.

In contrast, the actual omitted energy has the following rigorous **lower** bound:
\[
\|H^--H_q\|_2^2
\ge
\underbrace{\|H_{216\cdot23}-H_{216}\|_2^2}_{13/384054}
+
\underbrace{\|H_{216\cdot67}-H_{216}\|_2^2}_{7033/143396616}
=
\frac{2096055}{25285603288}
\approx0.00008289519439683459.
\]
The two increments are orthogonal to \(\mathcal F_q\) and to each other. For the first assertion, integrate out the omitted prime coordinate. For the second, condition on the mod-216 coordinate and use the zero conditional means on the two distinct prime coordinates. Both increments are projections of \(H^--H_q\) onto these orthogonal directions.

This gives a strict obstruction. An abstract nonnegative completion can match \(H_q\), carry zero mass \(\epsilon\), and fit the scalar energy budget. If an exact energy rather than an upper budget is supplied, extra variance can be added on the positive part without changing its mean or zero mass. The completion need not match the two omitted profiles as separate conditional constraints. Their energies were used here only to prove that the scalar budget is large enough. Likewise, concentrating allowable zero mass on \(A\) does not preserve the published individual slice caps. The allocation test with those extra constraints is a distinct calculation.

## Filtration and uniform-transfer audit

- **Conditional orthogonality requires measurability.** In the previous reduction, \(q_0\mid s_0\) is essential when \(\mathcal R\) is defined mod \(q_0\). For arbitrary \(s_0\), use \(\operatorname{lcm}(q_0,s_0)\) in its place. A literal countercontrol is slice 71, where \(H_8=1\) and \(H_{216}=5/6\). On that slice the cross term when expanding \(H_{216}^2\) around \(H_8\) is \(-1/3\).
- **For a growing actual residual, there is a precise uniform condition.** Let \(Q=Q(X)\) be a full-profile modulus with \(\varepsilon_X=\mathbb E_X|G_X-H_Q|^2\). Let \(Q^-\) be its nonsplit part and \(b_Q=\prod_{p\mid Q,\ p\text{ split}}(1-1/p)\). The finite split norm kernels give \(H_Q\ge b_Q H_{Q^-}\) pointwise. For any actual residual \(R_X\) of positive window mass \(\rho_X\),
  \[
  \Pr_X(G_X=0\mid R_X)
  \le
  \Pr_X(H_{Q^-}\le\tau_X\mid R_X)
  +\frac{\varepsilon_X}{\rho_X b_Q^2\tau_X^2}.
  \]
  This uses actual class counts. If \(R_X\) is periodic mod \(Q\) and one substitutes Haar counts, the extra conditional error is \(O(Q/(X\rho_X))\). Thus a sufficient transfer condition is \(\varepsilon_X=o(\rho_X b_Q^2\tau_X^2)\), with the corresponding class-count error tending to zero. Global \(L^2\) convergence alone gives no such guarantee for a shrinking \(R_X\). In particular, \(G_X\) must not be treated as \(L^2\)-close to the **nonsplit** profile. [#208 full-profile approximation](https://github.com/Samsen879/a303656/pull/208) · [#212 finite split-kernel domination](https://github.com/Samsen879/a303656/pull/212/files)
- **The wide-modulus diagonal survives under its stated unit hypotheses.** In the hyperbola step the progression error is \(O(AY[1+JY^{-1/4}+J^2Y^{-1/2}])\). In the square-divisor convolution, the \(JY^{-1/4}\) term sums with \(k^{-3/2}\), while the \(J^2Y^{-1/2}\) term sums with \(k^{-1}\). This confirms the earlier \(\log(2X)\) in the last error term and the leading coefficient for \(J=X^{o(1)}\). The calculation is a diagonal estimate. It does not supply the conditional off-diagonal or residual transfer bound.

The practical next certificate is therefore a **replacement calculation using finer conditional information**. Either retain omitted profiles as separate constraints and bound only their remaining energy, or use verified parent-cell caps in the allocation test. The eight-row profile with a scalar energy budget alone cannot prove the desired numerical gain.

---

**The published slice caps still leave a sharp obstruction to the scalar-energy method.** Even after conditioning jointly on 23 and 67 **and** every physical row of #1529, an abstract nonnegative completion can saturate both worst slices, 71 and 179, while respecting the published global cap and every mod-216 slice cap. I did not obtain a stricter actual exception bound. The calculation identifies the localized energy estimate that could still give one.

## Exact test with the slice caps imposed

Let \(Z=\{H^-=0\}\) be the nonsplit terminal zero event, and let \(r\) index the 216 parent slices. Write \(b_r\) for a valid conditional zero cap in slice \(r\). At a finite nonsplit modulus \(Q\) divisible by 216, let \(C_r(p;Q)\) be the minimum **conditional** energy cost of assigning zero probability \(p\) in slice \(r\), while retaining the exact values of \(H_Q\). The cost at a finer atom of mean \(h\) and assigned zero probability \(z\) is \(h^2z/(1-z)\). The sharp minimizer uses \(z=(1-h/t)_+\), with \(t\) chosen for the desired mass. The two-point completion attains the cost.

For a scalar **global** omitted-energy budget \(D\), the sharp test with the parent caps is
\[
\max_{\substack{0\le p_r\le b_r\\
                \sum_r C_r(p_r;Q)\le216D}}
       \frac1{216}\sum_r p_r .
\]
In particular, when the old global cap is \(\bar b=\sum_r b_r/216\), strict improvement in this relaxation is equivalent to
\[
 D<\frac1{216}\sum_r C_r(b_r;Q).
\]
For one slice \(r\), positive finite means in the other slices allow zero allocation there. Saturating \(b_r\) then costs \(C_r(b_r;Q)/216\) from a global budget. A **localized** conditional budget \(D_r\) instead has to be compared directly with \(C_r(b_r;Q)\).

These are replacement tests for the terminal event. They use the #208/212 projection and actual-window transfer, and retain the caps on the same parents that #1529 scores. [#208 finite profiles](https://github.com/Samsen879/a303656/pull/208) · [#212 terminal transfer](https://github.com/Samsen879/a303656/pull/212) · [#1529 physical and slice aggregates](https://github.com/Samsen879/a303656/pull/1529/files)

## Two exact countercontrols

I used the unrounded #1529 worst-slice cap
\[
b_*=\frac{730590323972772871}{3220063\cdot10^{15}},
\]
and its unrounded aggregate cap. The replay does not need the other 214 individual cap values.

**1. Joint 23/67 projection, with all 216 parent caps enforced.** Take \(Q_0=216\cdot23\cdot67=332856\). The actual omitted nonsplit energy is at least \(551/285768\), the energy of \(H_{216\cdot7}-H_{216}\). For every vector of valid slice caps \(b_r\le b_*\), the energy needed to saturate **all** those caps is at most
\[
\frac1{216}\sum_r H_{216}(r)^2\,\frac{b_*}{1-b_*}
=\frac{1594950707264504155}{6529350239342928460656}
\approx 0.000244274032.
\]
That is below the omitted energy \(0.001928137510\). The estimate uses the fact that, on any refinement of a parent of mean \(m\), allocating zero mass \(p\) costs at most \(m^2p/(1-p)\). It follows from the threshold formula and Cauchy–Schwarz on its active atoms. Thus retaining the joint 23/67 profile alone cannot improve the aggregate by the scalar-energy method, even with the full slice-cap vector enforced.

**2. All #1529 physical rows, plus the joint 23/67 projection.** Take
\[
Q_*=216\cdot7\cdot19\cdot31\cdot11\cdot71
          \cdot43\cdot127\cdot271\cdot23\cdot67
   =1586215633700434968.
\]
The exact \(Q_0\) histogram in each of slices 71 and 179 has 1,541 atoms, minimum \(456530/559383\) with multiplicity 90, and 99 atoms active at the threshold for \(b_*\). It gives
\[
 C_{71}(b_*;Q_0)=C_{179}(b_*;Q_0)
 =\frac{8580619043945312497040271091}{56565033709213294052378457559396}.
\]
Refining from \(Q_0\) to \(Q_*\) can only **lower** the minimum cost. To see this, preserve the zero allocation in each \(Q_0\) atom and apply the mean-based upper bound to its finer atoms.

All \(Q_*\) means are positive. The frozen selector leaves at least 1,095 of its \(315\times5\) classes. The \(43,127,271\) lift keeps at least 10 of 21 \(v\)-lifts in each surviving class. The new \(23,67\) rows both have \(5^{18}\)-order 11, so together they delete at most two of the 11 further \(v\)-lifts. The selected phase has a positive low-prime norm kernel, and every surviving odd-prime remainder in these ten rows is a unit.

The cost to saturate **both** worst slices and assign zero mass elsewhere is therefore at most \(1.404581084\cdot10^{-6}\) in global energy. The actual remaining energy is at least
\[
\|H_{216\cdot59}-H_{216}\|_2^2
=\frac{3875}{679184872}
>5.705368537\cdot10^{-6}.
\]
This increment is orthogonal to \(\mathcal F_{Q_*}\), since 59 is omitted. The constructed total zero mass is \(2b_*/216\), about **2.10080524 ppm**, below the global cap. Hence this countercontrol respects every mod-216 cap, preserves the entire \(Q_*\) profile, and blocks a stricter cap on either worst slice from the global scalar budget. It does not saturate the global cap at \(Q_*\), or enforce finer per-address zero caps.

**What remains.** On each worst slice the 59 increment also gives a conditional omitted-energy lower bound of \(625/169796218\approx3.68088287\cdot10^{-6}\). This is below the coarse saturation cost \(0.000151694757013\). The explicit physical live-class floor gives only \(C_r(b_*;Q_*)\ge 2.07215675056\cdot10^{-7}\), which lies below that already-proved omitted energy. So the floor alone cannot close the localized test. A proof needs a sharper lower certificate for the cost at the actual finer profile and a **conditional upper** certificate for its remaining energy. The present comparison decides neither the localized test nor a global gain at \(Q_*\).

---

**At slice 71, the sharp allocation cost at the full \(Q_*\) is between \(9.7494628509\cdot10^{-5}\) and \(1.1167443942\cdot10^{-4}\).** Both bounds come from a 45,353-atom projection, without enumerating \(Q_*\). I also certified \(1.5866311376\cdot10^{-5}\) of the actual **conditional** omitted energy. This gives a concrete threshold for a replacement proof. The remaining conditional energy would need an upper bound of \(8.1628\cdot10^{-5}\) or less. I did not certify that upper bound.

There is a strict obstruction to one way of bounding the remainder. Any estimate that leaves the 83 block uncomputed and charges it using the global-to-slice factor 216 already exceeds the **upper** allocation-cost bound. This is a limitation of that estimate, not an obstruction from the actual local energy.

## A sharper lower and upper cost at the physical profile

Keep \(r=71\), the unrounded worst-slice cap \(b_*=730590323972772871/(3220063\cdot10^{15})\), and the full \(Q_*\) from the preceding result. Its odd primes above 3 are
\[
P=\{7,11,19,23,31,43,67,71,127,271\}.
\]
I used only \(A=\{7,11,19,31\}\) as the projected target coordinates. For an atom \(x\) on these four rows, let \(h_A(x)\) be the actual profile \(H_{216\prod A}\) in slice 71. For each \(p\in P\setminus A\), compute
\[
m_p(x)=\max_{t\bmod p}
 \mathbb E_{\rm labels}\!\left[
 \nu_{216}(r-h)\prod_{a\in A}\nu_a(x_a-h)\,
 1_{h\equiv t\bmod p}\right],
 \qquad h=3^c+5^d.
\]
The expectation uses the **joint** eventual exponent cycles modulo \(216p\prod A\).

For these inert primes \(\nu_p(u)=(1+1/p)-1_{u=0}\). The product inequality \(\prod(1-u_p)\ge1-\sum u_p\) therefore gives the following pointwise lower profile above each \(A\)-atom:
\[
g(x)=\max\!\left(0,\ 
 \prod_{p\in P\setminus A}(1+1/p)
 \left[h_A(x)-\sum_{p\in P\setminus A}\frac{p}{p+1}m_p(x)\right]\right)
 \le H_{Q_*}.
\]
For a prescribed zero allocation, the cost \(h^2z/(1-z)\) increases with \(h\). Thus the exact allocation cost on the \(g\)-histogram is a **lower** bound at \(Q_*\). The allocation cost on the \(h_A\)-histogram is an **upper** bound, by preserving each coarse atom’s allocation and optimizing it across its finer atoms using their common mean.

| Input to the allocation test | Active atoms | Cost at \(b_*\) |
|---|---:|---:|
| Lower profile \(g\) | 648 | \(0.00009749462850986325\ldots\) |
| Actual projected profile \(h_A\) | 666 | \(0.0001116744394153466\ldots\) |

The smallest certified lower-profile value is \(1675282188085130952704/2671781958014170149225\approx0.6270280\). The lower cost uses the whole histogram, including its low end. [#1529 caps and physical rows](https://github.com/Samsen879/a303656/pull/1529/files)

## Conditional energy with the cross terms retained

For an odd inert prime \(p\), write \(g_p(u)=1/p-1_{u=0}\). At fixed \(r\), adding \(p\) to already-read rows \(B\) gives the omitted increment
\[
\mathbb E_{\rm labels}
 \left[\nu_{216}(r-h)\prod_{b\in B}\nu_b(t_b-h)\,g_p(t_p-h)\right].
\]
The whole low-coordinate kernel stays **inside** this expectation, before squaring. For two labels whose difference is \(\Delta\), integration over \(p\) gives \(1_{\Delta=0\bmod p}/p-1/p^2\). Integration over a row \(b\in B\) gives \(1-1/b^2+1_{\Delta=0\bmod b}/b\). Hence the conditional squared increment can be computed by weighted collision counts on subsets of \(B\). This retains all terms sharing the same outside conductor.

Using \(B=\{7,11\}\) for the ten omitted primes
\[
47,59,79,103,151,163,191,199,211,251
\]
and \(B=\{43\}\) for the \(7^2/7\) increment gives the exact finite contribution
\[
D_{\rm fin}=0.00001586631137576187\ldots.
\]
The \(7^2/7\) component alone is \(1819/3687943203\). These eleven components are orthogonal **inside slice 71**. Each has zero mean in its own omitted coordinate or lift and uses only retained coordinates otherwise. They are also projections of \(H^- - H_{Q_*}\). The remaining energy is therefore nonnegative, and
\[
D_{\rm rem}\le 81628/10^9
\quad\Longrightarrow\quad
D_{71}<C_{71}(b_*;Q_*).
\]
This would give a strict replacement of the slice-71 cap.

The general Fourier truncation has the same grouping. If \(\theta\) indexes a nonsplit character, condition on \(n=r+216z\) and group by \(\alpha=216\theta\bmod1\). Then
\[
D_r=\sum_{\alpha:\,\operatorname{den}(\alpha)\nmid Q_*/216}
 \left|\sum_{216\theta=\alpha}\widehat H^-(\theta)e^{2\pi i\theta r}\right|^2.
\]
For outside conductor \(d=\operatorname{den}(\alpha)\) coprime to 6, the block has the direct upper bound
\[
\frac1{d^2}\sum_{(a,d)=1}
 \left|\mathbb E_{\rm labels}
 \big[\nu_{216}(r-h)e^{2\pi i ah/d}\big]\right|^2
\le \frac{64}{9}\frac{\Pr_{\rm labels,labels'}(h\equiv h'\bmod d)}{d}.
\]
This follows from the odd primitive Gaussian Fourier magnitude \(1/d\), full Parseval on the weighted label histogram, and \(0\le\nu_{216}\le8/3\). It avoids a factor 216 for these blocks.

There are also exact support restrictions for the other blocks. Higher 2-adic digits beyond mod 8 are invisible in the nonsplit profile. Once \(c\) is restricted by its odd inert rows and its parity, \(3^c\) is uniform on the remaining mod-8 lifts, since the odd inert orders have 2-part at most 2 and \(9\) generates the units \(1\bmod8\). For a fixed odd outside modulus \(d\) coprime to 6, primitive ternary depth \(e>1+v_3(\operatorname{ord}_d(5))\) vanishes. Conditional on the outside exponent class and mod-8 data, \(5^d\) as a function of the exponent is uniform on the corresponding deeper ternary lifts. These support reductions still leave a tail to bound. [#208 projection and Fourier normalization](https://raw.githubusercontent.com/Samsen879/a303656/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md)

**A concrete limit of scalar tail transfer.** The global squared norm of \(H_{216\cdot83}-H_{216}\) is \(6517/11395122456\). Charging that one uncomputed block by 216 costs \(0.0001235328541168\ldots\), already above the upper cost at \(Q_*\). A truncation using that charge cannot certify a slice-71 gain while leaving 83 in the scalar remainder. The direct conditional calculation is needed. Neither this obstruction nor the finite energy lower bound decides the actual slice test or a global gain.

## Replays

Run `python3 -I -B scalar.py`, `python3 -I -B parent_caps.py`, and `OPENBLAS_NUM_THREADS=1 python3 -I -B localized.py` (the last needs NumPy). Root and independent audit verified the exact controls. No whole-Q* enumeration is required.
