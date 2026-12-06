# A303656: earliest verified full-window onset s=65 via the actual exponent clock

For every real \(X\ge 2^{2^{65}}\), the inherited full-window obstruction density with the original floor denominator is strictly below **224.202242748242 ppm**. The simpler four-prime version gives **224.202249816270 ppm**. The previously verified earliest onset was `s=66` in [#2372](https://github.com/Samsen879/a303656/pull/2372). These are certificates for the full-window obstruction bound, not a proof of the original conjecture, the critical Boolean short-window claim, or a claim at `s=64`.

All scalar entries below use exact rational rounding:

| Clock cofactor exclusions | Complete `B_Q` ceiling at scale `10^24` | Split-5/17 whole-window payment ticks | Strict ppm cap |
|---|---:|---:|---:|
| Four | 1635120103 | 664809860 | 224.202249816270 |
| Ten | 1577360025 | 657741832 | 224.202242748242 |

This composes the new complete-tail result with the independently sealed 7,200-row conditional split-5/17 window layer in [Wave 286](https://github.com/Samsen879/a303656/tree/2977099a04aeffd9f1fb813377af2a198cb18408/analysis/research-index/wave-286). Both window implementations reproduce every tick. An independent directed tail implementation using a different logarithm, cube-root and rectangle rule gave smaller upper ceilings 1635120066 and 1577357839, respectively. With split-5 alone and the four-prime tail, an independent version gives the weaker unconditional cap 224.202272783652 ppm.

### Conditional cofactor estimate

For an unretained prime \(p\), let \(a=\operatorname{ord}_p3\). For \((m,pP_0)=1\), write \(k=\operatorname{ord}_m3\). The actual stationary collision probability satisfies
\[
\boxed{\rho(p^\nu m)\le \rho(p)\frac{\gcd(a,k)}{k}}\qquad(\nu\ge1).
\]

Condition on the four exponent residues that determine the collision modulo \(p\). In each row where that collision holds, fix the other three whole-modulus exponent addresses. The remaining 3-exponent is still uniform on its prescribed class modulo \(a\). Its image modulo \(m\) is uniform on a coset of size \(k/\gcd(a,k)\), and the additive collision modulo \(m\) specifies at most one value in that coset. Summing over the actual successful rows modulo \(p\) proves the inequality. The argument permits arbitrary retained powers in \(m\), including powers of 5.

For example, the literal eventual laws give \(\rho(13\cdot25)=1/160\), attaining this conditional bound. The previous bound \(\min(\rho(13),1/\operatorname{ord}_{25}3)\) gives \(1/20\).

Summing all omitted powers of \(p\) and all mixed cofactors now costs
\[
\frac{\rho(p)}{p-1}\,\mathcal C(a),\qquad
\mathcal C(a)=\sum_{(m,P_0)=1}\frac1m\frac{\gcd(a,\operatorname{ord}_m3)}
                                                  {\operatorname{ord}_m3}.
\]
Thus the logarithmic cofactor factor depends on the actual clock \(a\), which is much smaller than \(1/\rho(p)\) in the main integration range.

### Exact exclusions within the cofactor layers

If \(k/\gcd(a,k)\le n\), then \(m\) divides \(3^{aj}-1\) for some \(j\le n\). Put \(S_\varphi(n)=\sum_{j\le n}\varphi(j)\). After adjoining \(P_0\) and the finitely many split primes used for the exclusions, the resulting LCM has log-size at most \((11/10)aS_\varphi(n)\). The cyclotomic product gives this bound using \(\log3<1.099\), \(a>H_3\), and the adjoined log-mass below \(400000\). The explicit totient-ratio estimate therefore bounds the reciprocal cofactor mass in this layer by
\[
U_a(n)=\frac{891}{3700}
       \bigl(\log a+\log S_\varphi(n)+1/10\bigr)+\frac3{185}.
\]
Here the excluded low Euler factor exceeds \(37/5\), and the reciprocal-log error is at most \(0.12\) before division by that factor. [Rosser–Schoenfeld, Theorems 15–16](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)

For a chosen split prime \(s\) of 3-order \(d_s\), the cofactor prime \(s\) is absent from layer \(n\) whenever
\[
n<\frac{d_s}{\gcd(d_s,p-1)}.
\]
Indeed \(a\mid p-1\), and its presence would require \(d_s\mid aj\) for some \(j\le n\). Its absence removes the Euler factor \(s/(s-1)\). This is a restriction on the **same marked prime** whose collision is being charged.

Use the exact discrete identity \(1/r=\sum_{n\ge r}1/[n(n+1)]\). For each \(n\), express the product of the guaranteed exclusion factors as a positive sum of indicators of nested residue sets. For a set of \(s\) reduced classes modulo \(M\), the upper and lower theta slopes are \(s(1/\varphi(M)\pm1/(840\log Z))\). The full set uses the ordinary prime envelope. A layer with slopes \(u,\ell\) therefore has reciprocal measure bounded by
\[
\frac{Z}{(Z-1)\log Z}\frac{u\,dq}{\ell Z+q}.
\]
Apply the original P1 order quantiles within each positive layer. The diagonal and non-diagonal kernels are now \((A\log u_3+B)/(u_3u_5)\) and \((12/5)(A\log m+B)/(mh)^{2/3}\). Both are products of decreasing positive functions, so the Fréchet comparison applies without assuming independent orders. The original retained-power charge and \(9/Z\) baseline are carried in full. [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085), [P1 joint order and mixed-tail proof](https://github.com/Samsen879/a303656/tree/44805280456228a4caa32824da7bd8452514b7ab)



## Rigorous positive splitting and AP packing

Write D and E for the diagonal and non-diagonal finite-field terms in #2342, and f=gcd(a,k)/k. The independent bound rho(p^nu m)≤1/k also holds, so
```
rho(p^nu m) ≤ min((D+E+3/p)f,1/k) ≤ (D+E)f + min(3/p,1/k).
```
It is the last term, not a naive clock replacement, that is paid by the previously certified 9/Z. Conductors omitted only through too-high powers of retained primes are carried separately. All cofactors are included, including retained powers of 5 with the eventual zero 5-axis value.

For a full reduced-class union S with theta slopes u,ℓ, cumulative log-prime mass q above Z obeys q≤theta_S(p)−theta_S(Z)≤up−ℓZ. This bounds the reciprocal weight as a decreasing function of its mass rank. If the order-restricted primes are considered, inadmissible ones occupy slots with zero kernel. Use the full union for the lower bound at Z, never a lower bound on an order-restricted subfamily. The two order quantiles and the reciprocal rank are rearranged together via nonnegative layer-cake intersections; this is not statistical independence. Both log-numerator kernels are decreasing positive products on the actual cutoffs. The far terms integrate with decay exponents 1 and 7/9; the endpoint term A/(2r) comes from the numerator logarithm.

Sources: [BMOR Theorem 1.2](https://arxiv.org/pdf/1802.00085) and [Rosser–Schoenfeld Theorem 15](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf). The adjoined low Euler factor exceeds 37/5. The tail error is below 0.12 before division since log log of the containing positive integer exceeds 21. The directed LZ is a strict lower log bound. Both BMOR moduli 336 and 5040 are within its 1/840 range. Wave 286 rechecks the retained powers and both moving physical AP endpoints `X-t, 2X-t` under endpoint guards valid for this Z. The actual denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\), not `X`.

## Reproduce

Run `python3 verify_tail.py` then `python3 window_seed.py` from this directory. The rational tail code checks the pinned inherited source hash before lifting its directed primitives. The window code verifies two exact independent directed scalar implementations against the same certified tail inputs and keeps the 7,200 actual local rows, physical endpoints, nonunit controls and modulus slack. See `window-receipt.txt`.
