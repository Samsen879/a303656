**The actual \((4,4)\) root mass is at most \(424{,}274{,}816\) ticks**, in the frozen normalization where all omitted \(17\)-free roots have mass at most \(714{,}049{,}643\) ticks. This bounds the entire \(17\)-tower contribution by **\(21{,}200{,}274\) ticks**, down from its uniform ceiling of \(26{,}597{,}071\). The calculation uses one total-mass budget and one bound on its \((4,4)\) subset. **The full \(s=67\) gate remains unproved.**

### Bounding the actual \((4,4)\) mass

Keep \(Z=19\cdot2^{61}\), the frozen first-power selection, and the original low-prime exclusions. A root \(r\) is in \((4,4)\) if both orders modulo \(r\) are divisible by 16. For odd prime powers, reduction to the prime preserves the 2-part of the order. Write \(\mathcal T_b=\{p\ne17:16\mid\operatorname{ord}_p b\}\) for \(b=3,5\).

In the positive omitted-prime union, write \(r=p^\nu m\), with \(p^\nu\) exceeding the retained depth. Keep the full cofactor \(m\) in the collision bound
\[
\rho(p^\nu m)\le \min\{\rho(p),1/\operatorname{ord}_m3\}.
\]
If the omitted prime \(p\) misses either tag, the cofactor \(m\) must supply that tag. If \(p\) supplies both tags, charge it to the narrower two-tag prime sum. This split also covers roots whose two tags come from different primes. (inherited complete prime-union bound)

**Cofactor charge.** Put \(S=2^{80}\). For \(35801\le t\le S\), take the inherited order LCM \(n(t)\), with \(\log n(t)<(9/25)t^2\). Among its divisors with reciprocal weights and the low primes excluded, the fraction divisible by a prime in \(\mathcal T_b\) is at most \(\sum_{q\mid n(t),\,q\in\mathcal T_b}1/q\). This follows from the finite divisor Euler product: a prime with depth \(e\) has inclusion fraction \((1/q-q^{-e-1})/(1-q^{-e-1})\le1/q\).

The sum is **less than \(2/5\) for either base**. The verifier uses the exact order test through \(10^6\), a wheel count through \(8\cdot10^9\), and an explicit prime progression bound through \(2^{168}\). Above \(2^{168}\), the LCM log budget pays the remaining reciprocal sum. The progression restriction is stronger than \(p\equiv1\bmod16\). When \(p\equiv17\bmod32\), a tag requires the base to be a quadratic nonresidue. This gives 12 allowed unit classes modulo 480 for either single tag, and 10 for both. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

Let \(I_P\) be the inherited cofactor integral. Integrating the marked divisor bound below \(S\) and the unmarked bound above \(S\) gives
\[
I_P^{\rm tag}(K)
\le \tfrac25\,\overline I_P(K)
   +\tfrac35\,\overline I_P(\max(K,S)),
\qquad
\overline I_P(K)=\frac{15}{37}\frac{(297/250)\log K+86/125}{K}.
\]
The extra receipts 10 and 8 are for the unscaled tail sums; we charge **3/5** of them, giving the outward-rounded mass bound 424,274,816 ticks.

The extra receipts use the inherited prime packing bound up to order \(T=10^{16}\). Above \(T\), they use
\(\log(1+Dt^2)\le\log(1+DT^2)+2\log(t/T)\) and integrate against the derivative of the same order kernel. Both tails extend to infinity.

**Two-tag omitted prime.** Here \(16\mid\operatorname{ord}_p b\) on both axes. Since
\[
\sum_{\substack{k\le t\\16\mid k}}\varphi(k)\le t^2/64+t/4,
\]
the cyclotomic log budgets are \(0.0172t^2\) and \(0.0252t^2\) on the two frozen order ranges. The ten progression classes give density \(5/64\). Combining the log budgets with the upper and lower progression bounds gives the usual packing kernel \(\log(1+Dt^2)\), now with density \(5/64\) and error \(10/36000\). Its two truncated Mellin receipts are \(23{,}533{,}348\) and \(23{,}051{,}726\) ticks.

Thus the corrected mass ledger is
\[
\left\lceil
\tfrac25(714{,}049{,}643)
+\tfrac35(184{,}506{,}506+23{,}533{,}348+23{,}051{,}726+10+8)
\right\rceil
=424{,}274{,}816.
\]
The \(184{,}506{,}506\) receipt keeps the old deep-power and \(3/Z\) costs at full rate after the common \(2/5\) share. (frozen ordinary envelope)

### Tower and whole-window scope

Let \(\beta=5/4-\Theta\). In every non-\((4,4)\) ordered cofactor fibre, at least one axis has two or more compatible clocks modulo 16. Those powers are distinct modulo 17, so the sum collision there is at most \(1/2\). The centered functional is bounded by \(\beta\) times that collision. The tower coefficient is therefore at most \(\beta/32\) off \((4,4)\) and \(\beta/16\) on \((4,4)\). Applying the two coefficients to disjoint actual root masses gives
\[
\left\lceil\frac{\beta}{32}
  (714{,}049{,}643+424{,}274{,}816)\right\rceil
=21{,}200{,}274.
\]

The retained-prime case is real. Prime 97 supplies both tags, and for every eligible \(97\)-free omitted root \(r\),
\(\rho(97^j r)\ge97^{-j}\rho(r)\) by Cauchy–Schwarz on the residue fibres. Multiplication preserves omission and the smoothness gate. In particular, the actual \((4,4)\) mass is at least \(97^{-2}\) times the total root mass. A mark rule that examines only the omitted prime would miss this contribution.

The new bound enters only the limiting tower part of the existing shared-exponent prefix comparison. It leaves the adaptive weight, the single prefix charge, and the physical denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\) in place. It does not supply the remaining bound needed to put the **full** limiting residual under \(49{,}076{,}240\) ticks. (original whole-window transfer)


Run `python3 -I -B check.py` for exact rational outward multiplication and all finite receipts. This bound is a partial limiting residual invoice, not a completed s=67 gate.
