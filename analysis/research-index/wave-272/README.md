# Wave 272 · independent A303656 audit for #787

| Published result | Verified scope |
|---|---|
| #2291 | The omitted retained-power envelope is 174,773 unmarked ticks. The separate centered ledger leaves 130,689,130 ticks as a sufficient target for its unpaid primitive branch. |
| #2298 | The unsquared Pell order excludes nonsplit depth \(v_2(r+1)\ge7\) on the original odd-anchor chart. At depths 3–6 the square gate permits at most one reciprocal branch. |
| #2295 | The same O4 moment inputs sharpen the stretched-exponential coefficient at fixed sufficiently large \(H/X^{2/3}\). The entropy reduction identifies the separate large-split-prime estimate that would remove the stretched factor. |

## #2291 · Disjoint whole-window \(s=67\) ledger

Keep the selected modulus \(Q\) with \(q_Z\mid Q\), \(Z=19\cdot2^{61}\), and the original \(17\)-free high-core restrictions. The argument does not require the full order LCM inside \(Q\). Write \(\rho(d)\) for the collision probability of the same two eventual exponent coordinates, used at all reductions. A retained omitted layer has modulus \(d=p^\nu m\) with \(p\mid Q,\ \nu>v_p(Q),\ (p,m)=1\). The three bounds below pay an upper envelope on its unmarked mass. For a conductor with multiple such primes, the positive union over possible witnesses is an upper bound on a singly assigned branch. [Pinned #2291](sources/2291/README.md) · [Original cofactor and prime-union bounds](sources/2138/ENERGY_COMPLETE_TAIL.md)

- **Irregular lift.** Since \(p\nmid (p-1)/\operatorname{ord}_p3\), irregular lifting is equivalent to \(3^{p-1}\equiv1\bmod p^2\). The published exhaustive range for base 3 contains \(Y=2^{49}\). The two cases through \(Y\) are 11 and 1006003. The high-core support excludes 11. For 1006003, \(p^3\le Z<p^4\), so the full cofactor cost is at most \((41/25)/[(p-1)p^3]\). For \(p>Y\), even allowing every retained prime, the missing exponent is at least two, and the prime-union envelope gains \(1/p\le1/Y\). Paying all those cases by \(T(Y)/Y\) gives a combined charge below 0.346 ticks before centering. Thus one integer tick pays the centered irregular charge. The historical exhaustive search is a published input. The checker verifies its range and both named congruences. [Dorais–Klyve, §4.1 and Table 5](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.pdf)
- **Regular lift, free top digit.** If \(p^{\nu-1}\nmid\operatorname{ord}_m3\), shifting \(c\) by \(\operatorname{lcm}(\operatorname{ord}_{p^{\nu-1}}3,\operatorname{ord}_m3)\) fixes the whole reduced address and runs through all \(p\) lifts. Keeping the second exponent fixed suffices. Consequently \(\rho(p^\nu m)=\rho(p^{\nu-1}m)/p\). Marginalization bounds the lower collision by \(\rho(m)\), and the full \(m\)-sum is at most \(41/25\). The geometric sum at each retained \(p\) is \(1/[p(p-1)p^{v_p(Q)}]\). For \(p\le Z\) use \(p^{v_p(Q)+1}>Z\). For eligible \(p\ge13\), \(1/(p-1)\le (7/6)\log(1+1/p)\), and the product of the latter factors is bounded by the inherited reciprocal divisor sum \(<81\). For retained \(p>Z\), use \(v_p(Q)\ge1\) and the convergent \(Z^{-2}\) bound. This gives **28,523** upward ticks.
- **Regular lift, linked top digit.** The cofactor order is at least \(p^{\nu-1}\), so the inherited large-order bound gives \(((6/5)\log(p^{\nu-1})+8/5)/p^{\nu-1}\) for the cofactor sum. With \(W=\lfloor\sqrt Z\rfloor\), the initial low-\(p\) term is bounded by \(p((6/5)\log Z+8/5)/Z^2\). For \(p>W\), the initial term is at most \(((6/5)\log p+8/5)/p^3\), whose integral from \(W\) is \(((3/5)\log W+11/10)/W^2\). Both prime-power series are bounded by the initial term times \((169/168)^2\), using \(p\ge13\) and at most linear growth of the logarithmic numerator. This gives **146,250** upward unmarked ticks, or **87,161** with the inherited centered coefficient \(\beta=5/4-\Theta\).

Rounding the sum of the three unmarked charges **once** gives 174,773. The earlier regular primitive cancellation from #2274 does include the phase period in the exponent shift. Its prime factors are 2 and 5, so it also leaves this top digit free, and every primitive additive character of that prime-power component cancels exactly. The unmarked base uses the ordinary collision energy, including its contribution at lower frequencies. A charge in that base does not pay the separate centered primitive energy. [#2274 phase-aware regular cancellation](sources/2274/README.md) · [#2267 primitive-denominator decomposition](sources/2267/README.md)

| Ledger row | Ticks |
|---|---:|
| Frozen ordinary two-axis receipt | 529,544,394 |
| Ordinary \(3/Z\) receipt plus retained-power envelope | 184,950 |
| Unmarked mass ceiling | **529,729,344** |
| Base with original \(3/2\) prefix transfer | 354,472,232 |
| One squared phase-prefix charge | 59,765 |
| Unweighted \((4,4)\) root cap | 239,953,763 |
| \(17\)-tower charge, before its orphan tick | 14,334,659 |
| Maximum integral limiting residual before isolating primitive modes | 169,957,271 |
| Sufficient total primitive target after the tower, orphan, retained-frequency charge and proper multiples | **153,872,357** |

The ordinary two-axis receipt uses the actual slightly smaller scale in the frozen #2233 verifier. The exact rounded result is 529,544,394 using both unrounded axes at that scale. The separate larger scale \(148619\cdot10^{18}\) safely charges the new positive terms. The \(3/Z\) receipt already accounts for the non-axis part of the earlier unretained-prime envelope. The \((4,4)\) cap uses \((2/5)U+(3/5)(184950+23533348+23051726+10+8)\) with the whole cofactor, including retained primes. Each root is charged at the appropriate tower rate once. The frozen \(3/2\) transfer applies to the additive group carrying the core residue, dyadic residue and exponent tag. The proof keeps the direct projections and periodic high-core axes, the separate prefix correction, the adaptive weight, both physical endpoints, and \(\lfloor2X\rfloor-\lfloor X\rfloor\). Exact squaring places 169,957,271 and 169,957,272 on opposite sides of the residual inequality. [Frozen #2233 setup and receipts](sources/2233/README.md) · [#2284 convolution input](sources/2284/A303656_round4_report_zh.md) · [#2255 two-tag tower](sources/2255/README.md)

The centered \(17\)-free primitive payments are assigned in the order below. Every later scope is restricted to the remaining conductors. A bound on a positive superset remains valid after this restriction, including for a conductor with multiple types of witnesses.

| Paid primitive branch | Ticks |
|---|---:|
| Regular powers, after free-digit cancellation | 87,161 |
| Large cofactor-conditioned subgroup outside the preceding branch | 9,074,803 |
| Shared-clock power at least \(2^{14}\) on the remainder | 7,613,270 |
| Conditional convolution slice on the remainder | 6,407,992 |
| Still-unpaid irregular retained powers | 1 |
| Total paid | **23,183,227** |

The old #2288 allowance of 6,270,633 falls to 6,270,632 by the new irregular payment alone. Under the updated base and tower ledger the same disjoint payments leave \(153872357-23183227=\mathbf{130689130}\) ticks. This is a **sufficient upper bound to prove** for the remaining low conditional subgroup and smooth shared-clock conductors. It is neither a bound already proved on that branch nor a lower bound on its true mass. [#2281 shared-clock branch](sources/2281/README.md) · [#2288 conditional convolution](sources/2288/README.md)

## #2298 · Exact H91 dyadic projection

For Gaussian-inert good \(r\) and nonsplit Pell character, Frobenius sends \(\theta=3+\sqrt{10}\) to \(-\theta^{-1}\). Thus \(\theta^{r+1}=-1\). The 2-primary order of \(\theta\) is \(2^{v+1}\), where \(v=v_2(r+1)\), and that of \(\gamma=\theta^{10}\) is \(2^v\). The actual \(E,S\) both have valuation 6. Hence the 2-primary exponents of the orders of \(\gamma^S\) and of \(G=\gamma^{2SB}\) are \((v-6)_+\) and \((v-7-v_2(B))_+\) respectively. The original chart requires \(\operatorname{ord}(\gamma^S)=gD\) with \(g\mid B\) and \(B,D\) odd. This is the condition that excludes depth 7 and above. The \(\gamma^{2S}\) test alone would allow depth 7, as the actual \(r=127\) control shows.

In the cyclic torus of size \(r-\chi\), the dyadic quotient of the coset \(C\langle G\rangle\) is tested by raising to \(M=(r-\chi)/2^h\), with \(h=\min(v,7+v_2(B))\) in the nonsplit case. This kills exactly the allowed dyadic subgroup as well as the odd part. For odd \(B\), \(C^M=1\) since \(v_2(2(E+Sb))\ge7\). In the split case the good Gaussian-inert primes have \(v_2(r-1)=1\), and the test is exactly the square subgroup. This is a test of the dyadic quotient. A full coset test also requires the odd part for the same orientation.

On a torus branch with half-trace \(a=2B_\pm-1\), the only possible square roots of \(\alpha\) are \(\pm(\alpha+1)/(2\sqrt{B_\pm})\). The trace and norm identities show that the square condition is exactly \((B_\pm/r)=1\). The \(A_\pm,B_\pm\) square signs agree on a torus branch, since \(a^2-1=1000A_\pm B_\pm\). If both reciprocal branches are in the torus, their sign product is \((5/r)\) because \(A_+A_-=1/20\). When nonsplit \(v\ge3\), \(r\equiv7\bmod8\) gives \((2/r)=1,\ (5/r)=-1\), so there is at most one square branch. At \(v=2\) the signs agree. On a square branch, the half-trace of a square root is \(\pm\sqrt{B_\pm}\), so a second square test gives the stated \((1+\sqrt{B_\pm})/2\) criterion. The sign choice is immaterial because \(-1\) in the torus is square at this depth.

An independent matrix powering replay checked the \(127\) threshold, the square branch of exact order 61 at \(487\), the failure of that frozen hit with \(W(Z_E)\equiv151\bmod487\), and the protected \(4017\cdot4259\) residue modulo \(4259^2\). It also separately enumerated torus membership and square-coordinate branches at good nonsplit inert primes below 2400, including actual depth-two two-branch controls. This is a finite cross-check of the general argument. Larger odd-part charts and the literal tenth H91 witness remain open. [Pinned #2298](sources/2298/README.md) · [Independent replay](receipts/independent.txt)

## #2295 · Fixed-large-multiple Hölder and entropy

The hypotheses are exactly the O4 positive and uniform moment inputs on the original determinant-24 windows. Let \(F=H/X^{2/3}\ge F_0\) and use the inherited \(\ell=\log v\), \(R=\log X/\ell\), \(\lambda=\log R\), \(c=\log2\), \(K=\log(C/a_0)>0\). Hölder at \(q=1+s\) gives exponent loss
\[
L(s)=\bigl[K+2\lambda(e^{cs}-1)\bigr]/s.
\]
For \(\lambda\ge K/c^2\), put \(x=cs=\sqrt{K/\lambda}\in[0,c]\). Taylor through degree three, with a fourth-order remainder at most \(x^4/12\) since \(e^c=2\), gives
\[
L(s)\le 2c\lambda+2c\sqrt{K\lambda}+cK/3+cK^{3/2}/(6\sqrt\lambda).
\]
The exact optimizer is interior in this range because \((c-1)e^c+1>c^2/2\). Its defining left side \((x-1)e^x+1\) is strictly increasing for \(x>0\). Expanding about zero gives \(x=y-y^2/3+O(y^3)\) for \(y=\sqrt{K/\lambda}\), and hence the stated optimum \(2c\lambda e^x=2c\lambda+2c\sqrt{K\lambda}+cK/3+O_K(\lambda^{-1/2})\). The improvement uses the same valid \(C,a_0\) as the old \(2\sqrt{K\lambda}\) loss, and its ratio to the old certified lower bound tends to infinity for fixed sufficiently large \(F\).

The weight construction is sharp up to a fixed factor for that abstract input. Each weight is at most \(w\le\exp(\min L_{K_*})\), which enforces \(Sw^s\le C(H/\ell)R^{2^{1+s}-2}\) simultaneously on \(0<s\le1\). The binary remainder costs \(O(\log w)\) occupied positions, negligible compared with \(S/w\) at fixed \(F\). It is a construction satisfying the moment inequalities and does not establish sharpness of the actual arithmetic bound.

On actual Boolean hits the identity \(U_m=2^{\omega_{>v}(m(m+24))}G(m)G(m+24)/(J_v(m)J_v(m+24))\) holds with every prime power retained. A split prime cannot divide both translates because their difference is 24. The modified weight \(h_vGJ_v\) has first-prime values 1 on small split primes, 2 on large split primes and 0 on inert primes. Its higher prime powers have uniform polynomial growth, giving \(O(p^{-2})\) terms in the Nair–Tenenbaum Euler product. Thus \(\mathbb E_U[G(m)G(m+24)J_v(m)J_v(m+24)]\ll1\) after the positive first moment. Since each factor is at least one, Jensen bounds the absolute logarithmic correction by \(O(1)\). The missing uniform input is the weighted **distinct** large split-prime estimate \(\mathbb E_U\omega_{>v}\le2\log R+O(1)\). That estimate would remove the stretched factor while retaining the \(2\log2\) exponent.

Independent progression factoring and Gaussian coordinate counts reproduced Boolean, Cauchy and Hölder counts \((182,136,146)\) and \((179,121,133)\) in the two finite windows. Here \(H=215444=\lceil X^{2/3}\rceil\) at \(X=10^8\), with test cutoff \(v=97\). The new analytical coefficient applies for \(F\ge F_0\), with sufficiently large \(X\). It gives no analytical improvement at \(H=X^{2/3}\) and no \(H/\log X\) bound at fixed \(F\). The separate primitive-row lower bound from #2276 retains its earlier scope. [Pinned #2295](sources/2295/README.md) · [Inherited O4 moments](sources/2276/positive_moment_lemma.md) · [Nair–Tenenbaum, Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

## Reproduction and index status

The source map has immutable commits, Git blob IDs and SHA-256s. The portable checker verifies the seal, then optionally reruns the nine published scalar and finite gates and the independent checker. Run from this directory.

~~~sh
python3 -I -B verify.py
python3 -I -B verify.py --full
~~~

The earliest verified effective onset remains #2219 at \(s=68\), with cap 224.202340770387 ppm. Historical #367, #356, #693 and #765–774 retain their scopes. The literal C/T, H91 tenth and global zero rate remain open. This bundle is local.
