# Wave 294 hybrid clock and posterior audit

Both fixed moduli pass the full real-window transfer. Each strict cap applies to every real \(X\ge2^{2^s}\) with the denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). The safe rows use only the inherited correlated moments. The tighter rows also use the independently reproduced physical \(K_{42}\) certificate.

| Posterior input | \(s\) | Tail ceiling at \(10^{-24}\) | Rounded once, \(10^{-18}\) ticks | Strict cap in ppm |
|---|---:|---:|---:|---:|
| \(K_{42}<2/3\) | 63 | 915887981 | 790277924 | 224.202375284334 |
| \(K_{42}<2/3\) | 64 | 505039187 | 505727102 | 224.202090733512 |
| \(K_{42}<.277\) | 63 | 915887981 | 734044650 | **224.202319051060** |
| \(K_{42}<.277\) | 64 | 505039187 | 466951919 | **224.202051958329** |

The safe \(s=63\) row beats Wave 289's \(s=64\) bound by 113,917,039 ticks. The tight \(s=63\) row beats the previously verified enhanced Q1 \(s=64\) cap by 12,648,640 ticks. The two new \(s=64\) rows each beat the older enhanced Q1 \(s=65\) cap. Each comparison uses the exact original exception statistic. Wave 292 still supplies an earlier \(s=57\) onset at its own looser cap and separate later rows. [Actual-window invoices](receipts/window.txt)

## Full mixed cofactor split

The two parameter triples \((Z,H_3,H_5)\) are \((18\cdot2^{57},35000^2,1000^2)\) and \((20\cdot2^{58},36000^2,1000^2)\). The full modulus is \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\); its inert testing projection is the original \(Q_I\). At an unretained prime \(p\) the two actual orders \(a,b\) exceed their respective retained thresholds, so Q1's large-subgroup row applies to both. Write \(n=\operatorname{lcm}(a,b)\). Q1 gives the five kernel terms
\[
 \frac1{ab},\quad \frac6{\sqrt{abn}},\quad
 \frac{\sqrt{57}}{\sqrt a\,n^{1/4}\sqrt p},\quad
 \frac{\sqrt{57}}{\sqrt b\,n^{1/4}\sqrt p},\quad \frac{19}{2p}.
\]
The first term keeps the exact both-zero difference event. The actual joint group has size \(n\) in the prime field, so the \(2.1n^{3/2}\) relation-lattice capacity is available. The proof does not substitute this size for the generated group's cardinality at composite moduli. [Pinned Q1 sources](sources/Q1-source.zip)

Let \(m\) be \(p\)-free with \((m,P_0)=1\), \(k=\operatorname{ord}_m3\), and \(f=\gcd(a,k)/k\). The same collision, after conditioning on the four actual successful \(p\) addresses and fixing three full addresses, reads the last base-3 coordinate on a coset of size \(1/f\), so \(\rho(p^\nu m)\le\rho(p)f\). The unconditional projection also gives \(\rho(p^\nu m)\le 1/k\). Therefore
\[
 \rho(p^\nu m)\le f(q_0+q_1+q_2+q_3)+\min(q_4,1/k).
\]
This algebra uses \(0<f\le1\) and remains valid for cofactors containing powers of 5. Summing all powers of the marked prime gives \(1/(p-1)\). The first four terms use the full marked-clock coefficient. For \(q_4\), write \(J(x)=\sum_{(m,P_0)=1}m^{-1}\min(x,1/\operatorname{ord}_m3)\). Then \(J(19/(2p))\le(19/2)J(1/p)\), and the original signed lower Abel endpoint gives
\[
 \sum_{p>Z}\frac{J(1/p)}{p-1}
 <\frac{15}{37}\frac Z{Z-1}\left(1.188+\frac{.688}{\log Z}\right)
   \frac{1.0003}{Z}<\frac1{2Z}.
\]
This gives \(19/(4Z)\). The positive higher-power union contributes separately. If \(p^\nu\nmid Q\) then \(\operatorname{ord}_{p^\nu}3>H_3\) on the allowed support, with no first-power replacement. The factor \(53/(10\sqrt Z\log Z)\) bounds the entire positive higher-power sum before the cofactor multiplication. [Exceptional-safe old cofactor bound](sources/COFACTOR_SELF_CONTAINED.md) · [Complete higher-power proof](sources/FULL_LCM_POWER_TAIL.md)

## Same-layer packing and directed integration

At level \(j\), the residual clock condition \(k/\gcd(a,k)\le j\) puts the cofactor in the LCM of \(3^{ai}-1\), \(i\le j\). The ten split-prime exclusions are guaranteed when \(j<d_r/\gcd(d_r,p-1)\). Their exact product on each reduced class modulo 5,040 decomposes into positive superlevel sets. The containing product has log size \(\le1.1a\sum_{i\le j}\varphi(i)\). At both points \(\log a>\log H_3>251/12\), so \(2.51/\log a<.12\). The established reciprocal divisor bound using the low Euler factor \(>37/5\) applies. The discrete weights \(1/[j(j+1)]\) and the positive \(\log j\) integral pay the infinite cofactor levels.

For each individual positive superlevel set with \(\theta\)-slopes \((\ell,u)\), its mass below prime cutoff \(P\) is bounded by \(uP-\ell Z\). The reciprocal-prime comparison is the same-layer pushforward of \(\frac{Z}{(Z-1)\log Z}\frac{u\,dq}{\ell Z+q}\). On this very measure the lower endpoint for \(p\) is \(\max(Z,(\ell Z+q)/u)\), by the additional lower box in \(p\). The log-counting bound uses the below-\(Z\) subtraction from that same class set. Thus each \(p^{-1/2}\) factor uses the same layer as its coefficient and order quantiles. All mod-5,040 applications are within BMOR's modulus and height domains. Equal-cardinality sets can be pooled after applying their identical upper and lower slope bounds. [BMOR Theorem 1.2](https://arxiv.org/pdf/1802.00085) · [Full conditional-clock source](https://github.com/Samsen879/a303656/tree/75c52451f57643be7a2be85b3c7004308b422262/analysis/r6_s65_whole_window_marked_exponent_clock)

The active variables \(a,b,n,p\) are only coupled via lower boxes. For every box the mass is at most the minimum of its marginal capacities. The inverse quantiles attain that minimum simultaneously on the common comparison measure. A logarithmic factor is combined with its own decaying variable first, giving \((A\log x+B)x^{-r}\) with \(r>0\) and a decreasing function on the actual permitted domain. In the term with \(b^{-1/2}\), use \(\log a\le\log n\) and combine with \(n^{-1/4}\). The other factors are positive decreasing powers. Tonelli on their positive Stieltjes representations justifies the common quantile bound with all marks and all correlations retained. Replacing the order by a lower-directed quantile is done on a decreasing product, before an upward log evaluation. The result uses no independent-order law.

The finite cells use decreasing left-endpoint kernels and directed upper log-masses. Beyond the last point \(R\), discarding positive order shifts and replacing the measure denominator by \(q\) gives decay exponents \(1,5/6,11/12,11/12\). The log slopes are \(1/2,1/2,1/2,2/3\). Exact positive integration gives the factor \(\{A\log v(R)+B+Ad/r\}/r\). The source's coarse and fine meshes independently replayed, and the separate atanh integration uses descending layer aggregation, integer Newton cube roots, and 72 pieces per dyadic interval. The window receipts use only the coarser established tail values. [Coarse](receipts/coarse.txt) · [Fine](receipts/fine.txt) · [Independent mesh](receipts/independent-tail.txt)

## Posterior minimum, raw diagonal and endpoint transfer

For each actual frozen phase and previous physical target history, \(w_t=U\Pr(\mathrm{survive},L=t)\) is bounded by \(U\nu_{\rm prior}(t)\). The actual conditional increment variance is \(p/(p-1)^2\,(\sum w_t^2-S^2/p)\). This derives the weighted clipping bound with \(K_{42}=\mathbb E[\kappa^{-2}S_Y^{-4}]\), retaining the common factor \(\lambda^{-2}\). The normalized prior with multiplier \(S\) would not justify the bound on shared clocks. Hölder gives \(K_{42}^3\le16K_{32}^2K_6<8/27\), supplying the safe rows. For the tighter rows, an independent replay reads the authenticated 226,191 physical records and 511 cube histograms and reconstructs the continuation across the 701 moves. It gives \(K_{42}\le276048209661/10^{12}<.277\). The continuation bound is checked against the frozen moments; the historical address enumeration is inherited. [Physical-moment receipt](receipts/physical-moment.raw.json)

The fresh independent 295-cell check verifies both complete 31-entry size-dependent signed tables. The entries exclude \(\lambda^{-2}\) and use the true 9 and \(5^{18}\) phase orders. At a real cutoff \(x\), use the smaller dyadic cutoff \(2^{\lfloor\log_2 x\rfloor}\); nested conditional expectation gives the correct direction. After multiplying by \((c_\star/k_0)^2=\lambda^{-2}\) once, take the minimum with the old test-energy bound. Every candidate bounds the same projection remainder. The resulting envelope is nonincreasing, so adjacent-pool and maximum-slope allocation both apply. The original split-mark multipliers, signed transients, terminal mass and retained-power charges remain in their existing positions. [All 62 signed-cap checks](receipts/signed-cap-table.txt) · [Physical signed interface](sources/THREE_HALVES_BAND_INTERFACE.md)

For the new diagonal coefficient, count both orientations of each equal numerical label. Exact 3- and 5-valuations give \(E/M\le1+20(\log c+2)^2/(9c)\) on the literal inner rectangles. Its correction decreases in \(c\) and is below \(10^{-12}\) already at \(2^{55}\). This domain contains both half-lines and extends the older Q1 \(2^{63}\) check. The bound \(\sum_{n\le y} r_2(n)^2\le16(y\log y+5y-\sqrt y+\sqrt y\log y/2)\) follows from the elementary square-box count and coefficientwise Dirichlet convolution. At \(y=2X\) its normalized bracket is below \(32\log X+240\), so the exact rational constant check yields \(7\log X/c^2\). The checker retains \(28=3+25=27+1\) and the nonintegral \(X=401/4\) denominator control. [Raw diagonal replay](receipts/equal-labels.txt)

The finite signed and weighted raw interfaces use the full \(Q\) and appropriate signed projections. Both translates of each label or ordered pair use the same multiset at the original \(X\), with physical endpoints \(X-\sigma,2X-\sigma\). The retained depths at \(5,17\) are \((26,14)\) and \((26,15)\); the exact first omitted powers exceed the order reservoir bounds. After the same positive envelopes are frozen at the onset, both allocations retain the exact denominator, the two endpoint reserve ticks, and the final single rounding. This audit preserves the historical priorities #367, #356, #693 and #765–774. A zero exception rate, pointwise universality, original \(C/T\) and the H91 tenth remain unresolved. [Inherited physical proof and exact guards](sources/physical-transfer-wave290.md)
