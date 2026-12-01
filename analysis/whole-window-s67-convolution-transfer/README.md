**The \(s=67\) gate remains open.** O1’s \(3/2\) convolution bound increases the limiting primitive allowance from \(27{,}545{,}774\) to **\(29{,}453{,}859\) ticks** on the fixed \(s=67\) ledger. A separate cofactor-conditioned energy bound pays a new, nonempty slice for **\(6{,}407{,}992\) ticks**. After the previously paid branches and the \(2^{14}\) shared-clock cut, that leaves **\(6{,}270{,}633\) ticks** for the remaining primitive conductors.

| Disjoint charge | Limiting ticks |
|---|---:|
| Previously paid regular powers and large conditional subgroups | 9,161,964 |
| Shared-clock powers at least \(2^{14}\) | 7,613,270 |
| New conditional convolution slice | 6,407,992 |
| Allowance left | **6,270,633** |

O1’s separate \(s=69\) scalar replay passed with strict numerator \(224202273484065\) over \(10^{18}\). The best certified **onset** is still \(s=68\). [O1 whole-window replay]

### What transfers from O1

Apply the \(3/2\) theorem on the additive group carrying the core residue, the dyadic sum residue, and the first-exponent tag. The two axis orbits send their actual exponents to
\[
(3^c\bmod d,3^c\bmod m,c\bmod n_j),
\qquad
(5^e\bmod d,5^e\bmod m,0).
\]
On the \(5\)-free cores both are periodic from the start. Their literal prefixes convolve to the actual joint phase law. Centering and primitive Fourier restriction are orthogonal contractions. Thus the old factor \(2\) in the squared prefix bound can be replaced by \(3/2\), with the short-exponent correction paid separately as before.

Using the packed receipts \(714{,}049{,}643\) and \(93{,}402\), the base charge becomes \(476{,}305{,}984\) and the squared phase-prefix allowance becomes \(59{,}765\). This certifies \(51{,}005{,}774\) limiting residual ticks before isolating primitive modes, giving the new primitive target above. The finite transfer still uses both physical endpoints and \(\lfloor2X\rfloor-\lfloor X\rfloor\). [O1 finite-amplitude theorem] · [Frozen \(s=67\) receipts]

### A new slice of the primitive measure

For \(d=pr\), \(p>Z\) prime, \(p\nmid r\), let \(u,v\) be the two subgroup sizes at \(p\) after conditioning on the ordered residues modulo \(r\). The induced \(p\)-orbits are multiplicative cosets. Centered additive-energy Cauchy–Schwarz gives, on each such pair of cosets,
\[
\rho_{p\mid r}\le \frac1p+\frac{16}{3}(uv)^{-3/4}.
\]
Extend the cofactor frequency to its complete sum, use Parseval modulo \(r\), and apply Jensen only within each cofactor sum bin. The centered phase norm is at most \(\beta=5/4-\Theta\) times the unmarked collision norm. Consequently
\[
\frac{A(pr)}{(pr)^2}
\le
\frac{\beta\,\rho(r)}{pr}
\left(\frac1p+\frac{16}{3}(uv)^{-3/4}\right).
\]
This uses the original shared exponents throughout. On the still-unpaid conductors with \((uv)^3\,2^{56}\ge p^4\), the cofactor sum \(<41/25\) and prime sum \(\sum_{p>Z}p^{-2}\le1.0003/(Z\log Z)\) give the \(6{,}407{,}992\)-tick charge. [Centered energy input, §4.1]

The slice contains a native example. With \(K=7\cdot11\cdot13\cdots53\) using the primes listed in the replay and \(D=7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29\), take \(p=98K+1\) and \(r=6D+1\). These primes give \(u=v=246822949499\). They pass the new product test, fail the earlier \(uv\,\operatorname{lcm}(u,v)\) test, and share no clock prime power at least \(2^{14}\).

### Where the remaining cancellation has to occur

For the other native cofactor \(r'=336K+1\), the same \(p\) instead has \(u=v=7\). On **every ordered cofactor fibre**, the phase sign \((-1)^e\) is fixed. Its twist therefore has exactly the same local squared Fourier norm as the unweighted fibre. That fibre has at most 49 sum values, so its normalized nonzero-frequency energy is at least \(1/49-1/p>1/50\). At the same time, the unconditional signed transform modulo \(p\) vanishes because \(\operatorname{ord}_p5\) is odd. Subtracting the zero cofactor frequency consequently removes none of this signed mode. A gain on this example must use cancellation **between** ordered cofactor fibres before squaring.

O1’s retained-LCM subtraction applies to the first-prime tail, but its retained-power argument requires the full order LCM to divide the retained modulus. The fixed \(s=67\) first-power selection does not supply that hypothesis. The remaining \(6{,}270{,}633\)-tick target includes those unaccounted powers as well as the low conditional products. [O1 retained-power argument, §4.4]


Run `python3 -I -B check.py` for independent exact arithmetic. This result is scoped to the specified support and does not decide the full conjecture.
