**A shared-clock prime-power bound pays a new part of the primitive remainder.** Charging conductors with a shared clock power at least \(2^{14}\) costs at most **\(7{,}613{,}270\) limiting ticks**, leaving **\(10{,}770{,}540\)** of the \(18{,}383{,}810\)-tick allowance. The charge applies after removing the two previously paid branches. I also verified a native squarefree conductor in the remaining support with nonzero primitive phase energy. **\(s=67\) remains unproved.**

### The shared-clock bound

Write \(k_b(n)=\operatorname{ord}_n b\) and \(K(n)=\operatorname{lcm}(k_3(n),k_5(n))\). Within the unpaid branch, consider conductors \(d=p^\nu m\) with an unretained prime \(p>Z\), \(p\nmid m\), and a prime power
\[
L=\ell^a\ge 2^h,\qquad L\mid \gcd(K(p),K(m)).
\]
The two shared clocks can come from different bases. The bound keeps all prime powers in the cofactor \(m\).

Fix \(p\le R=2^{90}\) and a cofactor order cutoff \(35801\le t\le S=2^{80}\). All eligible cofactors with \(k_3(m)\le t\) divide the inherited base-3 order LCM \(n(t)\), with \(\log n(t)<(9/25)t^2\). If \(L\mid K(m)\), some prime-power factor of \(m\) must supply \(L\). This either requires \(\ell^{a+1}\mid m\), or requires a prime \(q\mid m\) with \(q\equiv1\bmod L\). The first case costs at most \(1/(2L)\) in the reciprocal divisor measure. For the second, the eligible primes dividing \(n(t)\) number at most \(t^2\). Their reciprocals sum to at most \((1+2\log S)/L\), with a further factor \(1/2\) when \(L\) is odd because the progression step must then be even.

For each \(\ell\mid p-1\), it suffices to use its smallest power reaching \(2^h\). These powers are pairwise coprime, their product divides \(p-1<2^{90}\), and at most one is even. Thus the marked cofactor fraction in the divisor-product bound is at most
\[
\eta_h=
\frac{n_h/2+(n_h+1)(1+2\log S)/2}{2^h},
\qquad n_h=\lfloor89/h\rfloor .
\]
This is a divisor-counting bound. The collision estimate continues to reduce the **same** two exponent coordinates modulo \(p\) and \(m\). [Inherited cofactor and prime-union estimates]

Integrating below \(S\) charges \(\eta_h\) of the frozen \(529{,}544{,}394\)-tick ordinary two-axis budget. The cofactor tail above \(S\) costs at most 18 ticks before multiplication by \(\beta=5/4-\Theta\). I pay the full \(3/Z\) term and the full positive prime tail above \(R\), which cost \(10{,}177\) and \(8{,}546\) ticks, respectively, before that multiplication. The resulting alternatives are:

| Minimum shared power | Upper charge | Allowance left |
|---|---:|---:|
| \(2^{13}\) | 15,215,370 | 3,168,440 |
| \(2^{14}\) | 7,613,270 | 10,770,540 |
| \(2^{15}\) | 3,268,525 | 15,115,285 |
| \(2^{16}\) | 1,639,847 | 16,743,963 |

These are alternative cuts of the same branch. The remainder still includes conductors omitted through retained prime powers alone, when they did not qualify for the earlier regular-lifting charge. [Frozen ordinary budget] · [Cofactor-tail replay]

### Native smooth-clock obstruction

Let \(K_0=7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31\cdot37\cdot41\cdot43\cdot47\cdot53\). The actual primes \(p=98K_0+1\) and \(r=336K_0+1\) have order pairs \((49K_0,49K_0)\) and \((21K_0,336K_0)\). Both lie beyond the frozen selection horizon. Their squarefree product is in the original smooth support. Its conditional subgroup products are **343** and **6,912**, and its shared joint order is \(7K_0\), whose largest prime-power component is 53.

The \(m=8,j=0\) phase reads \((-1)^e\), and this centered mode is nonzero at every primitive CRT frequency of \(pr\). To see this, group each orbit sum by its residue modulo \(p\). Each nonempty coefficient is a sum of distinct powers of \(\zeta_r\), with signs on the \(5\)-axis. It has zero constant coefficient and cannot vanish by the prime cyclotomic relation. The resulting polynomial in \(\zeta_p\) likewise has zero constant coefficient and a nonzero coefficient, so it cannot vanish over \(\mathbb Q(\zeta_r)\). Thus the remaining smooth shared clocks do not force primitive cancellation, even when both conditional products are small.

The charges are for the limiting primitive vectors. The existing finite-prefix comparison still charges the \(79{,}686\)-tick squared allowance once and keeps the short-exponent correction, adaptive weight, and \(\lfloor2X\rfloor-\lfloor X\rfloor\) denominator. The \(2^{14}\) cut needs a further upper bound of **\(10{,}770{,}540\) limiting ticks** on its complement.


Independent root finite replay: `python3 -I -B check.py`.
