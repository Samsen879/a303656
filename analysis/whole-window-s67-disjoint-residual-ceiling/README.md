**The full limiting residual now has a certified upper bound of \(417{,}919{,}676\) ticks**, using the frozen ordinary core envelope. The new bound applies to the \(17\)-free component and is combined with the \(17\)-tower bound under a single mass budget. It improves the uniform residual ceiling by \(7{,}633{,}445\) ticks. The certificate is still **\(368{,}843{,}436\) ticks above** the \(49{,}076{,}240\)-tick allowance, so **\(s=67\) remains unproved**.

### The \(17\)-free component

Write \(U=714{,}049{,}643\) for the frozen upper bound on total core collision mass in ticks. Let \(M\) be the actual part of that mass on omitted \(17\)-free cores, and let \(M_j\) be its submass where both multiplicative orders are divisible by \(2^j\). I obtain
\[
M_2\le657{,}277{,}149,\qquad M_3\le521{,}475{,}580.
\]
These are bounds on nested subsets of \(M\). Each subset is used only for the increase in the residual coefficient at its threshold.

For a prime \(q\ne17\), mark axis \(b\) when \(2^j\mid\operatorname{ord}_q b\), for \(b=3,5\). Prime-power lifting preserves the 2-part of this order. In the positive omitted-prime union \(r=p^\nu m\), an omitted prime missing either mark forces the full cofactor \(m\) to supply it. An omitted prime supplying both marks goes into the smaller two-mark prime sum. For example, the retained primes 41 and 73 have order pairs \((8,20)\) and \((12,72)\). Together they supply both level-3 marks on a \(17\)-free core even when its omitted prime has odd clocks. The cofactor case is essential. [Complete prime-union input]

The new cofactor estimate uses the **finite divisor product** of the order LCM. If its marked-prime reciprocal sum is at most \(\sigma\) and its smallest eligible marked prime is at least \(p_0\), the marked divisor fraction is at most
\[
1-\exp\!\left(-\frac{p_0}{p_0-1}\sigma\right).
\]
Indeed, the exclusion factor of a prime of depth \(e\) in the reciprocal divisor measure is \((1-1/p)/(1-p^{-e-1})\ge1-1/p\). This product is over divisors of the LCM. The collision law still uses the shared exponents.

Through cofactor order \(S=2^{80}\), the verifier gives marked fractions \(\eta_2=167/200\) and \(\eta_3=559/1000\), valid on either axis. Above \(S\), the unscaled remainder costs the inherited \(10+8\) ticks, multiplied by \(1-\eta_j\). The reciprocal bounds use 12 residue classes modulo \(30\cdot2^j\) for either single mark and 10 for the joint mark. For \(v_2(p-1)=j\), the relevant base must be a quadratic nonresidue. The exact small-prime test, wheel count, and upper and lower progression bounds are included in the replay. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

For the two-mark omitted primes, \(\sum_{2^j\mid k\le t}\varphi(k)\le t^2/(4\cdot2^j)+t/4\) supplies the reduced cyclotomic log budget on each axis. The resulting Mellin charges sum to \(185{,}467{,}396\) ticks at level 2 and \(92{,}867{,}237\) at level 3. Adding the deep-power charge \(184{,}506{,}506\) and the tail charge 18 gives the inputs to
\[
M_j\le
\left\lceil \eta_j U+
(1-\eta_j)(184{,}506{,}506+\text{two-mark charge}_j+18)
\right\rceil .
\]
The common \(\eta_j U\) share already pays \(\eta_j\) of the deep-power charge. [Frozen ordinary envelope] · [Inherited tail receipts]

### Disjoint recombination

The ordered-clock calculation bounds the \(17\)-free residual by
\[
G(M)=c_0M+(c_2-c_0)\min(M,657277149)
             +(\beta-c_2)\min(M,521475580),
\]
where
\[
(c_0,c_2,\beta)=
\frac{(380410462772849,\ 427216566203969,\ 457705987195169)}
     {768000000000000}.
\]
The coefficient changes only when both order clocks reach the next threshold. The verifier compares all 25 capped order pairs with this three-level bound.

For \(17\mid d\), use the smaller of the generic charge \(\beta(U-M)\) and the ordered tower charge
\[
\frac{\beta}{32}\bigl(M+\min(M,424274816)\bigr)+1.
\]
Here \(424{,}274{,}816\) is the corrected \((4,4)\) root cap. The extra tick covers towers whose \(17\)-free root is still retained. Their exponent is at least 16, \(\rho(17^\ell r)\le 1/(16\cdot17^{\ell-1})\), and the retained-root reciprocal mass is below 200. Summing the resulting geometric series costs less than one tick. [Ordered \(17\)-tower replay]

The total is maximized where the two \(17\)-present bounds meet. Before that point both \(G\) and the ordered tower bound are nondecreasing. After it, the slope of \(G\) is at most \(\beta\), while the generic charge falls with slope \(-\beta\). This gives the stated \(417{,}919{,}676\) ticks. The result enters only the limiting residual term. The shared-exponent finite-prefix charge still enters once, and the adaptive weight and physical denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\) remain in the whole-window transfer. [Whole-window transfer]



Run `python3 -I -B check.py` for independently replayed numeric caps. Uses previous analytic prime-union, tower and physical-transfer bounds. Does not certify s=67; the remaining gap is 368,843,436 ticks.
