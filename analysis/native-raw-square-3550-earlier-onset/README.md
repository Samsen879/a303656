# Raw-square refinements for earlier native whole-window onsets

The raw-square refinements move the verified onset from \(2^{4089\cdot2^{50}}\) to **\(2^{3550\cdot2^{50}}\)** under the certified physical \(K_{42}<0.277\) bound. The new cap is **224.202653929351 ppm**, also below the tighter #2447 cap at \(2^{2^{62}}\). The logarithmic onset is 13.18% lower than the previous earlier-onset point.

| Onset \(X\ge\) | \(K_{42}<2/3\), strict cap in ppm | \(K_{42}<0.277\), strict cap in ppm |
|---|---:|---:|
| \(2^{3650\cdot2^{50}}\) | **224.202744834915** | 224.202635363780 |
| \(2^{3550\cdot2^{50}}\) | 224.202765088092 | **224.202653929351** |

These bounds hold for every real \(X\) in the indicated range. The statistic counts exceptions in \((X,2X]\) and divides by \(\lfloor2X\rfloor-\lfloor X\rfloor\). The safe row at 3650 improves its #2447 comparator. The safe row at 3550 exceeds that comparator. [Audited #2447 baseline](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-305/README.md)

### Raw-square changes

**Large prime divisors of a literal gap.** Put \(c=.99\log X\), and let \(h\) be a nonzero difference of two actual labels. Then \(|h|\le e^c/2\). Each distinct prime \(p>c^2\) dividing \(h\) uses more than \(2\log c\) of \(\log |h|\). Consequently
\[
\sum_{\substack{p\mid h\\p>c^2}}\frac1p<\frac1{2c\log c}.
\]
Let \(T=5G/37\) be the existing upper bound on reciprocal mass of all \(c^2\)-smooth conductors coprime to \(P_0\). Every divisor in the high rough sum has a unique smooth part and a nontrivial rough part. Summing the latter over full geometric series and using \(\prod_p(1-x_p)\ge1-\sum_p x_p\) gives
\[
\sum_{\substack{d\mid h,\ (d,P_0)=1\\
                 d\text{ has a prime factor }>c^2}}\frac1d
\ \le\ \frac{T}{2c\log c-1}.
\]
This replaces \(26(1+2\log c)/c\) in the high raw row. The marked-low rough charges and the equal-label diagonal retain their original payments. [Original weighted raw-square decomposition](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-279/archive-excerpts/M1/agent_raw/WEIGHTED_RAW_BRIDGE_CANDIDATE.md)

**Smooth omitted conductors and the full retained prefix.** Write \(a=.91c\), \(b=.621c\), and \(M=T-2S_-/15\). On the omitted smooth high support, the base-3 preperiod is zero. The reciprocal-weighted base-5 squared preperiod is at most \(3T/8\), from the full geometric Euler factor at 5. Applying the existing \(3/2\) convolution theorem on each whole conductor and then taking the direct-sum norm gives the upper bound
\[
\sqrt{E_H^{\,\mathrm{new}}}
=\sqrt{\frac32\left[M\left(\frac1a+\frac1b\right)
                                 +\frac{3T}{8b^2}\right]}
  +\frac{\sqrt{3T/4}}b.
\]
The high payment keeps \((\sqrt{B_H}+\sqrt{E_H^{\,\mathrm{new}}})^2\), plus the new rough term.

For the separate full-\(Q\) prefix row, the old formula \(\Phi\) upper-bounds twice the sum of the two axis energies. The squared preperiod sums with Gaussian weights \(w(d)/d\) are at most \(3S/2\) and \(9S/16\), where \(S\) is the frozen reciprocal-divisor upper bound for \(Q\). The same theorem therefore gives
\[
\Phi^{\mathrm{new}}
=\left(\sqrt{3\Phi/4}+\frac{\sqrt{3S}}a
                       +\frac{\sqrt{9S/8}}b\right)^2.
\]
This applies to every retained prime power. The omitted smooth sum and the retained prefix sum use disjoint conductor sets. Both preperiod arguments allow a preperiod longer than the literal prefix. [Whole-conductor convolution theorem, §§3–4](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-294/sources/UNIVERSAL_THREE_HALVES_CONVOLUTION.md) · [Full-prefix Parseval bound](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-259/archive/PREFIX_L2_REFINEMENT.md)

At 3550, restoring just the old retained-prefix row gives **1,099,990,969** tight payment ticks. Restoring just the old high-raw row gives **1,167,383,900**. Both exceed the **1,074,534,816** target. With both changes the two scalers agree on **1,068,922,941** ticks. The signed estimate itself is unchanged.

### Exact receipts and whole-window scope

Both points keep \(H_3=32768^2\), use the full \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\), and retain the original \(Q_I\) construction. The tail entries below are outward units of \(10^{-24}\). I reran two directed meshes at each new modulus.

| Exponent multiplier | \(Z\) | \(H_5\) | Directed tail ceilings | Paid ceiling |
|---:|---:|---:|---:|---:|
| 3650 | \(28\cdot2^{55}\) | \(13000^2\) | 1,704,123,528 and 1,700,246,939 | 1,710,000,000 |
| 3550 | \(27\cdot2^{55}\) | \(13500^2\) | 1,736,251,464 and 1,732,322,264 | 1,740,000,000 |

The meshes retain the complete mixed-cofactor and higher-power charges. The bound at \(H_3=2^{30}\) uses the audited sharper reciprocal-log guard. The terminal knapsack costs are \((1881,960,874)\) and \((1880,960,878)\), respectively. Both replays give 802131219569 at scale \(10^{12}\) for the maximum terminal factor. [Directed atanh mesh](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295/sources/inherited-independent-tail.py) · [Directed power-series mesh](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295/sources/s62_tail.py) · [Audited \(H_3=2^{30}\) guard](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295/tail_audit.py)

The two strongest earlier rows have the following exact invoices. The total is rounded once, before adding the frozen numerator \(224201585006408\) and two reserve ticks.

```text
3650 safe   [3690276, 230291268, 1, 2985750, 90649072, 832212141, 1]
            total 1159828505   numerator 224202744834915

3550 tight  [3690276, 234527915, 1, 3069782, 93204084, 734430886, 1]
            total 1068922941   numerator 224202653929351
```

The full-modulus logarithmic slack exceeds \(1.53\cdot10^{16}\) and \(1.01\cdot10^{16}\), respectively. Both nominal axis floors also exceed \(Z\). At each fixed modulus the new rough bound decreases with \(c\). The new smooth and retained bounds decrease by the inherited monotonicity of \(M/c\), \(\Phi\), and the added preperiod terms. The signed band envelopes are frozen at the certified endpoint. Both shifted evaluations use \(X-\sigma,2X-\sigma\) with the same label multiset at \(X\). For integral \(\sigma\) their floor difference equals the original denominator exactly.


### Portable replay and strict bounds

Use your checkout of the maintained theorem index at commit `13e3868a4902346fa0ca3ebf5a20a24e4fd0848b` as the source archive. Set `INDEX` to its `analysis/research-index` directory. From this release directory run:
```sh
python3 -I -B guard.py
python3 -I -B replay.py "$INDEX"
python3 -I -B directed_tail.py "$INDEX/wave-295/sources" series
python3 -I -B directed_tail.py "$INDEX/wave-295/sources" atanh
```
The additional directed atanh replay uses 72 mesh subdivisions and gives independent upper numerators 1,693,209,240 and 1,725,184,341. The series reconstruction gives 1,700,246,939 and 1,732,322,264. Both independently clear the paid ceilings, for the same parameter tuples and all mixed/high-power terms. The $1/100$ Euler inflation guard uses a directed lower bound on the actual log Z; replacing it with the much coarser constant 38 is not sufficient for this guard. The physical moment is the previously audited separate bound, not supplied by this release. These are whole-interval density bounds, not a pointwise proof. The pure s=61 target remains open.
