# A303656 independent audit · Wave 222

[Scope and dependency graph](scope.json) · [Source map](source-map.json) · [Receipts](receipt-index.json)

**The scalar energy obstruction passes.** At the nonsplit eight-row #1529 modulus, an abstract completion can retain at least the published global zero mass while meeting the given scalar energy constraint. **The fixed-cell clipping result also passes**, with positive mass of true labels at scale \((\log X)^{2-\beta}\) for every fixed \(\beta>\log 2\) on the stated literal branch and fixed refinements. Neither calculation improves the global cap.

## Filtration and exact allocation

In #208, \(V_X\) is the full signed-ordered Gaussian weight divided by \(N_0=(\log X)^2/(\log3\log5)\), with exponent multiplicities and the zero remainder included. The normalization for the transfer is \(G_X=V_X/\pi\). On Haar target space the joint eventual exponent law and Gaussian norm law push forward under each divisibility reduction. Thus \(H_q=\mathbb E(H\mid\mathcal F_q)\), where \(\mathcal F_q=\sigma(n\bmod q)\). By #212 the terminal zero event agrees almost surely with that of \(H^-\), and at nonsplit \(q\), \(H_q=\mathbb E(H^-\mid\mathcal F_q)\).

On an atom with mean \(h>0\) and zero probability \(z\), Cauchy–Schwarz on the positive set gives conditional variance at least \(h^2z/(1-z)\). The two-point completion at \(0,h/(1-z)\) attains it. A zero-mean atom is forced zero. For a proposed total mass exceeding the forced mass, the minimizing positive-atom allocation satisfies \(z=(1-h/t)_+\), because the marginal cost \(h^2/(1-z)^2\) is common on active atoms. The breakpoints and threshold are rational for rational inputs. If parent caps are also imposed, they give separate linear constraints; for disjoint parents with feasible caps each binding parent sets its own reduced threshold. This augmented calculation is outside the scalar obstruction.

For the cost upper bound, work under a probability measure with mean \(m>0\) and prescribed zero probability \(p\) at least the forced mass. Let \(u\) be the mass of active atoms, including forced zero atoms. At the minimizing threshold, the active first moment is \(t(u-p)\) and \(m\ge t(1-p)\). The cost is \(t^2(u-p)-\int_{\rm active} h^2\), hence at most
\[
t^2p(u-p)/u\le t^2p(1-p)\le m^2p/(1-p).
\]
This includes forced zeros. If the global forced mass already reaches the target, it already obstructs improvement. Otherwise, subtract the forced mass outside the selected parent and allocate the rest inside; the resulting \(p\) is feasible and no larger than the stated parent-relative target. For an exact rather than upper energy budget one can add variance on a positive atom at fixed conditional mean and zero probability, splitting its positive mass between two strictly positive values.

## Independent exact energy and obstruction

Direct CRT convolution, independently of the supplied primitive-character subtraction, reproduces the mod-216 histogram \(36,72,36,72\) at the values \(7/12,5/6,13/12,4/3\). It gives
\[
\left\|H_{216\cdot23}-H_{216}\right\|_2^2=\frac{13}{384054},
\qquad
\left\|H_{216\cdot67}-H_{216}\right\|_2^2=\frac{7033}{143396616}.
\]
The modular norm kernel at each omitted inert prime has one solution at zero and \(p+1\) at nonzero targets. The checker convolves with the genuine joint exponent law and checks projection back onto all 216 classes.

For nonsplit \(q\) divisible by 216 and omitting 23 and 67, Haar coordinate independence and the zero conditional means over the respective prime fibers make the two increments orthogonal to \(\mathcal F_q\) and to each other. Their inner products with \(H^--H_q\) are their own squared norms. Therefore their sum, \(2096055/25285603288\), is a lower bound for the omitted scalar energy. On the mass-\(1/6\) parent of mean \(7/12\), allocating the global target \(\epsilon=224202027299178/10^{18}\) costs at most \(1830983222943287/23967714908068918368\), strictly below that lower bound. This obstructs a strict gain for the published eight-row modulus using scalar energy alone. **Separate omitted-profile constraints or published parent-cell caps can change the optimization.** The abstract completion need not satisfy either.

The fixed-cylinder second moment requires \(q_0\mid s_0\), so the cross term vanishes there under martingale orthogonality. Otherwise use \(\mathrm{lcm}(q_0,s_0)\). Slice 71 indeed has \(H_8=1\), \(H_{216}=5/6\), and cross term \(-1/3\) if one incorrectly conditions on slice 71 at modulus 8. For fixed cylinders, #208's full-profile error and conditional class counts transfer the moment; \(W\le N_0V_X/4\) gives the coefficient \(\pi^2/(16\alpha^2)\). Only the unresolved energy is charged by \(1/\rho\).

On a growing residual use the **full** finite profile with error \(\varepsilon_X\). Split-kernel domination \(H_Q\ge b_Q H_{Q^-}\) gives the stated zero-event error \(\varepsilon_X/(\rho_X b_Q^2\tau_X^2)\); if the residual is \(Q\)-periodic, replace actual counts by Haar only with the stated \(O(Q/(X\rho_X))\) conditional error. The estimate does not follow by substituting the nonsplit profile into the full-profile approximation. Fixed-cylinder actual zero-event transfer uses the closed-set Portmanteau direction.

## Fixed-cell clipping

The independent replay reconstructs the selector winner, the \(10/21\) tight fiber, the 26,326 surviving phase classes, and all three original integer norms. Two distinct mod-7 deletions and one mod-3 deletion are the worst case per live fiber. The surviving-label ratio is \(26326/(72\cdot33075)\), with the factor \(1/72\) coming from the half logarithmic \(c\)-interval and the \(1/36\) phase. The eight-prime mean constant is \(410706247680/433224641423\).

For the fixed cells an independent proof of clipping can use the unconditional positive moment bound in #1156, whose cost under restriction is only the inverse fixed cell density. Equivalently, the supplied Shiu progression bound applies to the multiplicative positive-integer function \(f^{1+\delta}\), with prime values \(2^{1+\delta}\) at split primes and zero at inert primes. Its exponential prime-power bound and subpower growth meet the hypotheses, and the intervals have length comparable to \(X\) after any fixed division by nine. Choosing \(2^\delta-1<\beta\delta\) makes the mean loss \(o(N)\). The fixed-cylinder second moment then gives the displayed lower probability via Cauchy–Schwarz, and \(B\ge W_K/K\) holds pointwise. [Shiu's progression theorem](https://geodesic.mathdoc.fr/item/JRAM_1980__313_152201/)

The wide-modulus diagonal error is consistent with the disk discrepancy \(O(A(J\sqrt Y+J^2))\): the hyperbola aggregate is \(O(AY[1+JY^{-1/4}+J^2Y^{-1/2}])\), and the harmonic sum split at \(J^2\) costs \(O(1+\log(2J))\). After \(Y\mapsto Y/k^2\) the two modulus-dependent terms sum with \(k^{-3/2}\) and \(k^{-1}\), respectively. This verifies the stated logarithmic factor and leading coefficient in the subpower range. For moving unions the claimed positive-mass transfer uses density bounded below, common positive label ratio, and small enough moduli for the uniform first moment, as in the stated subpower range; it gives no claim at the square-root endpoint or for arbitrary shrinking single cells.

The clipping argument is a **conditional true-label lower bound on a tested finite branch**. The earlier #1156 result is the distinct whole-label Gaussian-to-Boolean transfer with an input Gaussian lower-tail estimate and an actual-fiber Cantelli option. Neither identifies moments on the terminal residual needed here. The historical #367, #356, #693 and #765–774 scopes, protected H91 9/47/e73, #1529/#1629 bounds, and unresolved \(C,T\) status are unchanged.

Run `python3 -B check.py --full` for both independent controls. The pinned predecessor papers are proof inputs; their historical large runs were not repeated.
