# Native whole-window signed and raw certificate at genuine s=61

The hash-pinned replay below reproduces both earlier-onset certificates and runs both complete directed tail meshes at each fixed modulus. It also certifies a **new, looser cap of 224.203100170913 ppm at genuine \(s=61\)**. The tighter 3550 cap remains open at \(s=61\). The exact decomposition locates the obstruction in the signed bands through \(2^{26}\), even after the omitted raw tail is sharply reduced.

All bounds are strict for every real \(X\) in the stated range. The numerator counts exceptions in \((X,2X]\), and the denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\).

| Onset | Safe \(K_{42}<2/3\), ppm | Physical \(K_{42}<0.277\), ppm |
|---|---:|---:|
| \(2^{2^{61}}\) | 224.203248213459 | **224.203100170913** |
| \(2^{3550\cdot2^{50}}\) | 224.202765088092 | **224.202653929351** |
| \(2^{3650\cdot2^{50}}\) | **224.202744834915** | 224.202635363780 |

The **3650 safe** result beats the #2447 safe comparator of 224.202762352401 ppm. The **3550 physical** result beats the separate #2447 physical comparator of 224.202659541226 ppm. The 3550 safe row exceeds its comparator. [Audited #2447 comparators](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-305/README.md) · [Previous \(s=61\) certificate](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-306/README.md)

### Proof of the two raw-row changes

Write \(c=.99\log X\), \(a=.91c\), \(b=.621c\), and \(T=5G/37\), the inherited reciprocal-mass bound for the \(c^2\)-smooth conductors coprime to \(P_0\).

For a nonzero literal label gap \(h\), \(|h|\le e^c/2\). The primes \(p>c^2\) dividing \(h\) have total logarithmic mass below \(c\), and each contributes more than \(2\log c\). Hence their reciprocal sum is below \(1/(2c\log c)\). Splitting a divisor into its smooth and rough parts, and extending the rough prime powers to full geometric series, gives
\[
\sum_{\substack{d\mid h,\ (d,P_0)=1\\
                  d\text{ has a prime factor }>c^2}}\frac1d
\le T\left[\prod_{\substack{p\mid h\\p>c^2}}(1-1/p)^{-1}-1\right]
\le \frac{T}{2c\log c-1}.
\]
This pays the high rough divisors. The equal-label diagonal and marked-low rough allowances stay in their original rows.

For the smooth omitted high conductors, let \(M=T-2S_-/15\). The subtraction uses retained smooth divisors already supplied by \(q_Z\). On this support the base-3 preperiod is zero, and the base-5 squared preperiod has reciprocal-weighted sum at most \(3T/8\), by the geometric factor at 5. The whole-conductor \(3/2\) convolution bound with the transient term gives
\[
\sqrt{E_H^{\rm new}}
=\sqrt{\frac32\left[M\left(\frac1a+\frac1b\right)+\frac{3T}{8b^2}\right]}
+\frac{\sqrt{3T/4}}b.
\]
The high row uses \((\sqrt{B_H}+\sqrt{E_H^{\rm new}})^2\) plus the rough bound above. The full mixed tail \(B_H\) and both split-mark charges remain paid.

For the separate retained-prefix row, primitive Gaussian Parseval gives weights \(w(d)/d\) over \(d\mid Q\). The previous \(\Phi\) bounds twice the sum of the axis energies. The weighted squared preperiod sums are at most \(3S/2\) and \(9S/16\), where \(S\) is the frozen reciprocal-divisor upper bound for \(Q\). Thus
\[
\Phi^{\rm new}=
\left(\sqrt{3\Phi/4}+\frac{\sqrt{3S}}a+\frac{\sqrt{9S/8}}b\right)^2.
\]
The omitted and retained estimates use disjoint conductor supports. Both allow preperiods longer than the literal prefix. [Weighted raw-square interface](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-279/archive-excerpts/M1/agent_raw/WEIGHTED_RAW_BRIDGE_CANDIDATE.md) · [Convolution theorem, §§3–4](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-294/sources/UNIVERSAL_THREE_HALVES_CONVOLUTION.md)

### Frozen moduli, tails, and physical windows

For each onset \(\ell\), freeze
\[
Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5)),\qquad
Q_I=216\!\!\prod_{\substack{p\mid Q,\ p\ge7\\p\equiv3\bmod4}}\!p .
\]
The two reservoirs retain all prime powers. The rows use \(v_5(Q)=25\) and \(v_{17}(Q)=14\), verified by the first omitted powers and their lifted orders. The scalers check the original weighted AP reserve, both axis floors, Euler inflation, and both lattice endpoints. For the 3650 and 3550 rows, the lower bounds on logarithmic lattice slack exceed \(1.53\cdot10^{16}\) and \(1.01\cdot10^{16}\), respectively.

Fixing \(Z\) fixes \(S_-\), \(S\), and the complete omitted-tail bound. With \(u=\log c\), \(G=(891/500)(2u+1/(4u))\). The derivative numerator for \(M/c\) is bounded above by
\[
\frac{891}{1850}(2-\log Z)+\frac{89}{375}\log Z<0
\]
because \(c>Z/2\) and \(\log Z>40\). The other new smooth terms decrease with \(c\), as do the retained-prefix terms. The rough bound is proportional to \((1+1/(8u^2))/(c-1/(2u))\), which also decreases. For the signed sum, the physical band norm envelopes decrease and the test-energy caps stay fixed. Freezing the complete onset envelopes therefore preserves the certified allocation on the real half-line.

Both shifted endpoints use \(X-\sigma,2X-\sigma\) with the same literal multiset built at \(X\). For integral \(\sigma\), their floor difference is exactly \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\). The two inherited reserve ticks cover the original conversion and periodic-head allowance. [Physical transfer and guards](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-294/sources/physical-transfer-wave290.md)

| \(\ell/2^{50}\) | \((Z,H_3,H_5)\) | Complete tail ceilings, in \(10^{-24}\) units | Paid |
|---:|---|---:|---:|
| 3650 | \((28\cdot2^{55},32768^2,13000^2)\) | 1,704,123,528 and 1,700,246,939 | 1,710,000,000 |
| 3550 | \((27\cdot2^{55},32768^2,13500^2)\) | 1,736,251,464 and 1,732,322,264 | 1,740,000,000 |
| 2048 | \((2^{59},27554^2,15092^2)\) | 2,618,767,959 and 2,612,952,226 | 2,620,000,000 |

The genuine \(s=61\) tail uses the five-kernel marked-clock bound in the smaller modulus. Its local subgroup hypothesis requires \(H_3,H_5\ge10^6\). At \(H_3=27554^2\), the containing integer has log-log greater than \(\log((2197/2000)H_3)>8(2.51)\). Thus the reciprocal-log error is below \(1/8\), and after division by \(37/5\) the offset uses \(5/296\) in place of \(3/185\). The two meshes retain all four integrated kernels and the fixed payment for the fifth kernel and omitted powers. [Q1 source archive and domain: archived Q1 provenance](https://github.com/Samsen879/a303656/pull/2410) · [Marked-clock integration proof](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295/sources/hybrid-proof-wave294.md)

Both exact scalers agreed on all seven outward row ceilings and the once-rounded sums:

```text
3650 safe   3690276 230291268 1 2985750 90649072 832212141 1   1159828505
3650 tight  3690276 230291268 1 2985750 90649072 722741006 1   1050357370
3550 safe   3690276 234527915 1 3069782 93204084 845589627 1   1180081682
3550 tight  3690276 234527915 1 3069782 93204084 734430886 1   1068922941
s61  safe   3690276 352162292 1 5246263 157115488 1144992732 1 1663207049
s61  tight  3690276 352162292 1 5246263 157115488  996950186 1 1515164503
```

### The remaining \(s=61\) obstruction

At genuine \(s=61\), I also restricted the last signed norm to its actual primitive support. Projection onto the inert primes through \(P=2^{50}\) kills exactly the conductors that use a prime above \(P\) in the difference of projections. The Gaussian reciprocal mass of this difference is its full mass times
\[
1-\prod_{\substack{P<p\mid Q_I}}(1+1/p)^{-1}
\le\sum_{\substack{P<p\mid Q_I}}\frac1p.
\]
From \(P\) through \(Z=2^{59}\), the inherited inert prime bound and partial summation give at most \(\tfrac12\log(59/50)+0.00004\). The reservoir primes above \(Z\) contribute less than \(K/(Z\log Z)<0.01\), with \(K=.334H_3^2+.49H_5^2\). Thus \(47/500\) is a valid factor on the terminal squared norm. This saves **2,024,157** tight signed ticks. It leaves the separate marked transients in place.

The 3550 physical target allows **1,068,922,941** total payment ticks. At \(s=61\), the new raw and fixed rows leave room for at most **550,708,623** signed ticks. The actual certified signed payment is **996,950,186**. Even setting the omitted tail to zero gives **1,166,001,755** total ticks, still **97,078,814** over the target.

The restricted-pool experiment is stronger than a terminal-only comparison. Giving every signed block above \(2^{26}\) zero cost leaves **623,404,533** signed ticks in the capped-norm calculation and **1,141,618,850** total ticks. This is an obstruction for the existing norm data. Within each pool \([\ell,r]\), the allocation proportional to \(d_i\) with total \(R_\ell-R_{r+1}\) is feasible by the maximum-slope rule and attains the Cauchy sum. The scalar relaxation therefore cannot supply a cheaper bound just by repooling. This gives no lower bound on the actual signed correlation.

With the complementary bands kept at their separately repooled ceiling of **425,645,689**, a sufficient one-sided target is **125,062,934** ticks for the signed block through \(2^{26}\), with the common marked transient paid once. The current calculation does not give that signed saving. **The 3550 cap remains unproved at \(s=61\).**


## Replay and precise scope

The supplied root guard uses rational directed log bounds and checks the actual marked-prime depths, log-modulus budget, retained phase periods, total added inert mass and the smaller-modulus totient offset. The archived three-point replay was independently rerun in full; both exact scalers and both mixed-tail meshes passed. For the full argument at s=61, the terminal remainder begins strictly above the actual projection cutoff 2^50. Its per-conductor norm envelope is uniform with respect to every added inert prime, so the exact fraction of reciprocal Gaussian mass on the supported conductors multiplies that envelope; it is not a claim of probabilistic independence of the exponents. The 2- and 3-primary factors and split-mark transient are not dropped. The zero-tail computation here is a diagnostic of the ledger, not a physical lower bound.

At maintained index commit `13e3868a4902346fa0ca3ebf5a20a24e4fd0848b`, set INDEX to `analysis/research-index`. Run `python3 -I -B guards.py` and `python3 -I -B bundle.py "$INDEX"`. The physical cap in this draft improves the old s=61 cap. The better 3550 cap in #2454 remains at a later onset; this is not a pointwise result.
