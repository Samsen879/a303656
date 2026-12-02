# A303656 independent theorem index, Wave 354

| Draft | Immutable head | Verified scope |
| --- | --- | --- |
| #2806 | `67861c01b5cf59cfb12cb123d0db297d52b8ad2e` | Lean weighted cubic partition by numerical shift and both exact physical-cut controls |
| #2807 | `4771effde64ae49a03a3bcbb9d678ddffb816d3a` | Fourth-power Euler product, all-equal asymptotic, lower-order off-diagonal terms, and rare tail |
| #2809 | `917e1fa0d3abe76ac3ce64e3b8bd1bab1d77ed88` | Sharp archived 60-class relaxation and conditional clipping criterion, retained as a historical estimate |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The #787 predecessor is pinned at head `70801a4c2de869ffec3eb5bd1c307ba0578c2e0d`, tree `22f1e377f33fc1495a4c21ffaf397af45efb1d41`, and the 70-path Wave 353 subtree `66b928aaa73b3053be8a2ead6ef10abd161b10a9`. Six predecessor index files were read back by exact Git blob. Priority chains #367, #356, #693 and #765–774 and the explicit-onset frontier are preserved. #2808 and #2811 are reserved for the next audit. [Draft pins](indices/immutable-pins.json) · [Dependency graph](index/followup-dependencies-354.json) · [Explicit-onset frontier](index/best-onsets.md)

## #2806. Weighted cubic partition

For a finite list of label occurrences and a natural-valued weight, group by the integer numerical shift and let \(g_s\) be the sum of the weights in that group. Each ordered triple is in exactly one of the all-equal, exactly-two-equal and all-distinct categories. The grouped sums are \(\sum g_s^3\), \(3\sum_{s\ne t}g_s^2g_t\) and \(6\sum_{s<t<u}g_sg_tg_u\). The factors count the three positions of the singleton and the six orders of distinct shifts. In the mixed sum the repeated side remains designated by \(s\). Grouping also respects an arbitrary coefficient that depends only on the numerical shifts. If the weight is constant in a fiber, \(g_s=M_sr_s\). The sum of the three parts is the cube of the total weight.

A positive denominator \(D\) sends the physical cut \((L/D,U/D]\) to the integer cut \((\lfloor L/D\rfloor,\lfloor U/D\rfloor]\). Cold Lean 4.28.0 checked 46 declarations. The two ordinary controls give \((70,468,252)\) on \((0,26]\) and \((333,2460,2166)\) on \((26,53]\). At the shift-28 zero-norm endpoint the two labels give eight ordered all-equal choices. At \(n=52\) the two mixed orientations are 12 and 6. Independent direct expansion checked both windows and a separate signed-shift fixture with unequal weights. The two reused Lean files are byte-identical to pinned #2782. [Lean receipt](receipts/2806-lean.txt) · [Independent arithmetic](receipts/independent.txt)

## #2807. Fourth moment and its tail

With \(N\) eligible labels and actual integer window length \(W\), the fourth moment is asymptotic to
\[
\kappa_4 WN(\log U)^7,\qquad
\kappa_4=\frac{(\pi/4)^8}{16\cdot7!}\mathcal H_4(1).
\]
For \(k>0\), \(f=1*\chi_4\) and \(2r(k)=f(k)+1_{\{k\text{ a square or twice a square}\}}\). The \(k=0\) term is separate. The two positive boundary families of size \(O(\sqrt{Y})\) contribute \(O_\epsilon(Y^{1/2+\epsilon})\) to the fourth-power substitution. From the three prime-power sequences of \(f\), the pointwise fourth power has Dirichlet series \(\zeta^8L(\chi_4)^8\mathcal H_4\). Removing those Euler denominators gives factors \((1-x)^7\), \((1+11x+11x^2+x^3)(1-x)^{11}\), and \((1-x^2)^7\) at 2, split and inert primes. The cancellation of the linear terms at odd primes gives absolute convergence for \(\Re s>1/2\), and the product at one is positive.

For the leading term, writing \(g=(\chi_4d_8)*H_4\), the largest-factor partition gives \(\sum_{n\le z}g(n)=O(z^{7/8}\log^6(2z))\). The product of the other seven variables is at most \(z^{7/8}\), and the character sum over the largest variable is bounded. Convolving by the absolutely weighted coefficients of \(\mathcal H_4\) preserves that bound. Splitting \(f^4=d_8*g\) at \(Z=(\log Y)^{64}\) gives \(Y(\log Y)^7/7!\) times \((\pi/4)^8\mathcal H_4(1)\) and an error \(O(Y\log^6Y(1+\log\log Y)^9)\). Switching the tail to the other divisor variable costs \(O(YZ^{-1/8}(\log Y)^{13})\). The factor \(1/16\) converts to canonical witnesses. The exact shifted length \(D_I(s)=(U-s+1)_+-(L-s+1)_+\) and \(\sum_s M_s^4=N+O(\log U(1+\log\log(3U))^4)\) give \(\sum_s M_s^4D_I(s)\sim WN\). The multiplicity estimate follows from the actual collision valuations at 3 and 5 and \(\max M_s\ll1+\log\log(3U)\); the sum of all label shifts is \(O(U\log U)\).

For a fixed pattern with \(k\le4\) distinct shifts and multiplicities \(m_i\), enlarge just the positive-norm segment and use the monic primitive forms \(z-U+t-s_i\) on \(U<z\le2U\), where \(t=\max s_i\). With \(x=y=U\), \(\alpha=1/2,\delta=1/8\), coefficient norm \(O(U^k)\), and tuple exponent \(1/10000\), all size and growth conditions of corrected Henriot **New Theorem 5** hold. \(F=\prod f^{m_i}\) has the required coprime-product bound with exponential base 16. Possible fixed primes at most \(k\) are bounded separately from the sieve, which begins at \(p>k\). A nonzero exponent tuple of maximum \(e\) has corrected density at most \(p^{-e}\) by necessary divisibility of one monic linear. At a good prime only one exponent can be positive. After multiplying the two factors, the coefficient of \(1/p\) is \(\sum_i f(p)^{m_i}-k\), whose non-character part is \(\sum_i(2^{m_i-1}-1)\). The log exponents are \(7,3,2,1,0\) for patterns \(4,31,22,211,1111\). Bad primes cost at most \(1+C/p\) relative to the good reference. The \(n=t\) term is a separate atom. [Henriot’s primary erratum, pp. 375–377](https://doi.org/10.1017/S0305004114000280) · [Original notation](https://arxiv.org/abs/1102.1643)

The anchored actual-gap row bound passes to repeated label weights \(M_s^m\) with an \(o(N)\) collision excess. Hölder over the \(\binom{k}{2}\) edges on the same tuple set gives \(O(N^k)\) for the weighted bad-prime product. The four off-diagonal patterns are \(O(WN^2\log^3U)\), \(O(WN^2\log^2U)\), \(O(WN^3\log U)\) and \(O(WN^4)\), respectively. Their total is \(O(WN^4)=o(WN\log^7 U)\). The last term has matching order by the first and second moments, a positive proportion with \(A=a/N\ge\pi/16\), and the mean \(o(1)\) of the normalized single-shift square sum \(S_2\). The distinct quartic is at least \(A^4-6A^2S_2\) by the union bound on repeated pairs.

For \(B\to\infty\) with \(B=o(\log U)\), Markov with the bounded normalized third moment gives tail proportion \(O(B^{-3})\) on \(A>B\). The truncated region contributes \(O(B)\) to the normalized fourth moment, so the tail holds \(1-o(1)\) of its mass. Exact finite controls reproduced the three Euler-factor types and all ordered quartic patterns on both windows. [Proof](sources/2807/PROOF.md) · [Pinned replay](sources/2807/ROOT_REPLAY.txt)

## #2809. Historical sharp relaxation and conditional clipping

All class moments are divided by \(W\). The archived 60-class first profiles \(m_r=(\pi/8)f_r\), directed second intervals, and the capacity floors \(z_r\ge60m_r^2\) give a unique minimizer of \(\sum_r m_r^2/z_r\). We independently reconstructed the first profile from a later complete exponent cycle and verified every cap against six earlier pinned replay receipts. An exact breakpoint scan reconstructed the rational second vector. The certificate checks all capacity floors with an upper bound on \(\pi/8\), all individual and overlapping directed budgets, and nonnegative prices on saturated mod-3, even mod-6 and mod-15 constraints. Where an individual cap is inactive, \((f_r/z_r)^2\) equals its group price. At an active individual cap it is at least that price. Any feasible displacement therefore has nonnegative scalar product with the objective gradient, establishing the sharp relaxation. Machin's arctangent formula gives an independent directed enclosure.

| Quantity | Directed interval |
| --- | --- |
| Coupled support minimum | \([0.897087968368,0.897087968369]\) |
| Total lower-third threshold at the optimizer | \([0.092171949322,0.092171949323]\) |
| Threshold in \(0\bmod3\) | \([0.058518380069,0.058518380070]\) |
| Threshold in \(1\bmod3\) | \([0.016784237823,0.016784237824]\) |
| Threshold in \(2\bmod3\) | \([0.016869331429,0.016869331430]\) |

A class of mass \(q\) with first and second moments \(m,z\) can attain support \(m^2/z\) and third \(z^2/m\) together using one positive atom of height \(z/m\), with the remaining mass at zero. Thus an upper-only third cap improves this relaxation only when it excludes the first–second optimizer. A finite upper bound with an unspecified constant supplies no such exclusion.

For \(x_s=M_s r(n-s)/N\), put \(A=\sum x_s\), \(D_3=\sum x_s^3\), \(R_4=A^4-\sum x_s^4\). The estimates give \(\mathbb E D_3=O(1/\log U)\) and \(\mathbb E R_4=O(1)\). Since \(\sum x_s^4\le A D_3\), clipping to \(Y=\min(A,B)\) preserves support and gives \(Y^4\le R_4+BD_3\) and \(\mathbf1_{A>B}A^3\le D_3+R_4/B\). Taking \(B=\sqrt{\log(3U)}\) sends the directed losses through degree three to zero and keeps the clipped fourth moment bounded. A genuinely additional third lower input \(L>T_G(z_*)\) and a matching clipped fourth budget \(D\) give the conditional improvement. The componentwise Gram inequality yields the penalty \((L-T_G(z))_+^2/K\), where \(K=D\max_{i\in G}(U_i/m_i)^2\). Strong convexity of the support objective and the Lipschitz bound for \(T_G\) give the additional amount \(\sigma(L-T_G(z_*))^2/(\sigma K+\Lambda^2)\). The required positive fixed-threshold gap is not supplied by #2809. The scalar signed-polynomial certificate and 625 rational clipping fixtures passed.

The **89.7087968368%** lower floor is historical and superseded for this route by #2813's reported **89.7361223691%** targeted refinement. The #2813 proof and replay are pinned as comparison evidence only. This wave does not audit that later theorem, publish a new global best, or assign an explicit onset. [Cap source pins](indices/cap-inputs.json) · [Historical proof](sources/2809/PROOF.md) · [Comparison pin](indices/comparison-2813.json)

## Offline verification

```sh
python3 -IB verify_bundle.py --run
python3 -IB verify_bundle.py --run --lean /path/to/lean-4.28.0/bin/lean
```

The bundle carries the Wave 353 local seal as parent and contains only the audited delta and compact antecedent evidence. GitHub was read only.
