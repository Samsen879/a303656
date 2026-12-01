# Condition on the native collision clock

Run `python3 verify_shell.py` and `python3 verify_middle.py`. The modulus-60 prime envelope is from [BMOR Theorem 1.2](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=5). The second note explicitly proves the transient term omitted from the first derivation. Both preserve the original physical cutoff and the same word-level collision.

Conditioning on the native collision clocks improves the original shell ceiling from \(4.61\times10^{-16}\) to **\(4.091\times10^{-16}\)**. With the other admitted sectors and the physical endpoint errors included, the same family of tests now has refund **below \(4.184\times10^{-16}\)**, down from \(4.7034\times10^{-16}\). This is a stronger obstruction for the admitted projection family. The unresolved sectors still need a lower estimate to certify \(s=75\).

### Condition on the collision before bounding the retained kernel

Keep the original shell \(Z<p\le4Z/3\), with \(Z=21\cdot2^{69}\), and write \(q=2^j3^e q'\), \((q',6)=1\). For a label difference \(h\), let \(K_m(h)\) be the autocorrelation of the Gaussian norm kernel modulo \(m\).

In the complete-orbit calculation, condition on the four individual exponent residues that determine the two labels modulo \(p\). The event \(p\mid h\) is now fixed. The retained \(2\)- and \(3\)-adic coordinates can still have unread digits:

- For \(p\equiv3\bmod4\), both \(p\)-orders have \(2\)-part at most two. Given the four exponent parities, the higher dyadic digits are uniform over the corresponding mod-\(8\) classes. Averaging \(K_{2^j}\) over those digits gives \(K_8\).
- For \(p\equiv2\bmod3\), the \(p\)-order of \(5\) is prime to \(3\). Given parity, its unread \(3\)-adic digits are uniform over the lifts of the corresponding mod-\(3\) unit. The base \(3\) is eventually zero on this coordinate. The averaged triadic kernel is \(K_3\), with values \(11/9\) at zero and \(8/9\) at nonzero differences.
- Where both reductions apply, average the product over the **same four parities**. Those parities may be read by both coordinates. An odd \(p\)-order leaves the corresponding parity uniform, and an even order fixes it.

This gives, class by class modulo \(60\),
\[
\mathbb E\!\left[{\bf1}_{p\mid h}K_{2^j}(h)K_{3^e}(h)\right]
 \le \frac83\,w_p\,\rho(p),
\qquad
\frac1{16}\sum_{(r,60)=1}w_r=\frac{2449}{3072}.
\]
For example, at \(p\equiv11,59\bmod60\), both parities are free on each label, and the joint factor is \(w_p=155/384\). The full parity check is in the replay below.

The bound transfers to the **literal prefixes**. On the even label differences in this problem, \(K_{2^j}K_{3^e}\) is a nonnegative sum of divisibility indicators with coefficient sum at most \(8/3\). Each term combined with \(p\mid h\) is a collision at a joint modulus \(p2^i3^f\). Apply the exact prime-power prefix identity and Young’s inequality there, using the transient-free bound on unit coordinates and charging the base-\(3\) transient where \(f>0\). More explicitly, the squared prefix error at any such modulus is at most
\[
\frac{50}{9C}+\frac{200e^2}{81C^2}
\le \frac{50}{9C}+\frac{2^{20}}{C^2},
\qquad C=\log X.
\]
The extra term is included below. The actual adaptive weight \(b\) still defines the same orthogonal layers. The upper bound uses \(b\le1\) after taking those weighted norms.

### Feed the collision weights into the packing bound

Bennett–Martin–O’Bryant–Rechnitzer’s explicit mod-\(60\) prime estimate gives, for \(x\ge Z\),
\[
(d-e_0)x\le \sum_{p\le x}w_p\log p\le(d+e_0)x,
\qquad d=\frac{2449}{3072},\quad e_0=\frac{16d}{840\cdot50}.
\]
For the shell primes of order at most \(u\), the ordinary log-LCM bound is still \(A_a u^2\), because \(0\le w_p\le1\). Combining it with the weighted prime envelope gives
\[
\sum_{\substack{Z<p\le4Z/3\\k_a(p)\le u}}\frac{w_p}{p-1}
\le \frac{\lambda(d+e_0)}{\log Z}
 \min\!\left\{
 \log\!\left(1+\frac{A_a u^2}{(d-e_0)Z}\right),\frac{29}{100}
 \right\}.
\]
Here \(A_3=7/20,\ A_5=53/100\), and \(\lambda=1000001/1000000\). The logarithm comes from Abel summation applied to \(\min(A_a u^2,(d+e_0)x-(d-e_0)Z)\). The cap comes from the whole-shell bound \((d+e_0)\log(4/3)+2e_0\). Integrating against \((3/2)u^{-5/2}\) reduces the shell’s two-base order coefficient from \(8.6954\ldots\) to below \(7.7240\). [Explicit mod-\(60\) prime estimate, Theorem 1.2](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf) · [N1 collision and log-LCM inputs](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

The shell-only product costs its improved first moment times \(1/(1-P)\), where \(P\) is the existing pointwise shell mass bound. Layers involving a retained-depth extension can still use the old bound \(99D/(1-P-D_{\max})\). That bound includes their mixed products with shell primes. The other previously admitted increments are unchanged. The physical transfer also retains the original multiplier cutoff \(d\le2^{2^{64}}\), the same periods \(qd,q[d,e]\), and the actual \(X<n\le2X\) endpoints. Its linear and quadratic endpoint errors are still bounded by \(2^{-300}\|G\|_b\) and \(2^{-300}\|G\|_b^2\). [Physical lattice and endpoint transfer](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached archive)



The gain comes from conditioning before averaging the retained kernel, with a separate finite-prefix payment. It leaves the unresolved middle-prime region open and does not certify a new onset. No GitHub changes were made.

---

The conditioned clock bound applies to two more parts of the unresolved middle region: **all remaining primes above \(128Z\)**, and primes below \(128Z\) with \(k^2m\ge p^{9/5}\), where \(k\) and \(m\) are the larger and smaller native orders. Those parts, including their mixed products with previously admitted layers, add less than **\(4.652\times10^{-17}\)** in periodic energy. The enlarged family’s physical refund is below **\(4.650\times10^{-16}\)**, over \(5.39\times10^{-18}\) short of the tested allocation’s requirement. The joint-prefix audit confirms the earlier shell ceiling. It needs no upward correction.

### Joint-modulus literal-prefix audit

Take \(M=p2^i3^f\) with \(p>Z\), \(0\le i\le v_2(q)\), and \(0\le f\le v_3(q)\). For base \(3\), the first \(f\) slots are distinct by their \(3\)-adic valuation and disjoint from the eventual orbit. Let \(L_3\) be the actual prefix length, \(k_3\) the eventual order modulo \(M\), and \(r_3=(L_3-f)\bmod k_3\). The squared counting norm of the difference between the prefix law and the eventual law is exactly
\[
\|\mu_{3,M}-P_{3,M}\|_2^2
=\frac{f+f^2/k_3+r_3(1-r_3/k_3)}{L_3^2}.
\]
On the cycle, the signed count vector is
\({\bf1}_{\rm remainder}-r_3/k_3-f/k_3\). The centered remainder sums to zero, so its cross term with the constant \(-f/k_3\) cancels. The \(f^2/k_3\) term is the remaining transient payment. Base \(5\) is a unit, so its corresponding formula has \(f=0\).

For the two-base convolution, expand the difference into the two single-axis errors convolved with probability measures. Young’s inequality followed by \((x+y)^2\le2x^2+2y^2\) gives
\[
\|\mu_{X,M}-P_M\|_2^2
 \le \frac{50}{9\log X}+\frac{25f^2}{324(\log X)^2}
 < \frac{50}{9\log X}+\frac{164}{(\log X)^2}.
\]
Here \(k_3\ge\operatorname{ord}_p(3)\ge32\), \(L_3\ge9\log X/10\), \(L_5\ge3\log X/5\), and \(f\le46\). The comparison retains the actual prefix endpoints. In particular, the earlier shell allowance \(2^{20}/(\log X)^2\) safely covers the transient. The replay also checks a literal example with nonzero remainder at \(M=11\cdot8\cdot9\). [N1 finite-prefix identities](https://github.com/Samsen879/a303656/pull/2138) (`PREFIX_L2_REFINEMENT.md` in the attached archive)

### Extend the conditional clock bound into the middle

Bennett–Martin–O’Bryant–Rechnitzer’s Theorem 1.2 applies to each reduced residue class modulo \(60\), with error at most \(x/(840\log x)\) for \(x\ge8\cdot10^9\). Since \(Z=21\cdot2^{69}\) exceeds this start, the existing clock weights \(w_p\) give the envelope
\[
d_-x\le\sum_{p\le x}w_p\log p\le d_+x,\qquad
d_\pm=d\pm\eta,\quad d=\frac{2449}{3072},\quad
\eta=\frac{16d}{840\cdot50}.
\]
This is unconditional and holds for every real \(x\ge Z\). [BMOR, Theorem 1.2 and equations (1.10)–(1.12)](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf)

Put \(Y=4Z/3\) and \(V=128Z\). For the remaining primes \(V<p\le Z^2\), the weighted order-packing integral with lower endpoint \(V\) yields
\[
\sum_{p>V}\frac{w_p\rho(p)}p
 <\frac{12V^{-3/4}}{\log V}+\frac2V .
\]
Indeed, the weight \(w_p\le1\) preserves the log-LCM bound. Abel summation with the weighted prime envelope replaces the ordinary packing parameter by \(A_a/(d_-V)\) and the prefactor by \(d_+/\log V\). Integrating the order terms gives the coefficient below \(12\) certified in the replay. [N1 collision and log-LCM inputs](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

For \(Y<p\le V\) with \(k^2m\ge p^{9/5}\), the mixed Gauss–Parseval estimate gives \(\rho(p)\le1/p+p^{-4/5}\). Retaining the lower boundary in partial summation against \(\sum_{p\le x}w_p\log p\) gives
\[
\sum_{p>Y}\frac{w_p}{p^{1+s}}
 \le\frac{d_+/s+2\eta}{Y^s\log Y},\qquad s=4/5.
\]
These two estimates bound the **conditioned complete-orbit** collision terms. For their literal counterparts, apply the joint-prefix estimate above to the nonnegative divisor expansion of \(K_{2^j}K_{3^e}\), whose coefficients sum to at most \(8/3\).

In the mixed-product expansion, keep those two retained kernels whenever the layer leaves the \(2\)- and \(3\)-adic depths intact. If a layer activates either depth, charge it separately by the pointwise \(6/Z\) bound for those extensions, times the new prime mass. All other products cost at most \(9/4\) pointwise: the old shell, retained-depth, and **entire** middle-prime masses together are below \(3/4\) before exponentiation. This also preserves the previously paid far-prime increment. Thus the new estimate accounts for cross terms without applying the \(2,3\)-adic saving to a layer that has removed either kernel.

The physical transfer uses the original cutoff \(d\le2^{2^{64}}\), the same periods \(qd\) and \(q[d,e]\), and both endpoints of \(X<n\le2X\). Its linear and quadratic error bounds remain \(2^{-300}\|G\|_b\) and \(2^{-300}\|G\|_b^2\). [Shaped lattice and endpoint transfer](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached archive)



The unresolved band is now \(4Z/3<p\le128Z\), with \(p^{1/9}<m<p^{2/3}\), \(k<p^{5/6}\), and \(k^2m<p^{9/5}\). The calculation narrows the region that can still supply the missing refund. It gives no lower bound for that region and certifies no new onset. No GitHub changes were made.