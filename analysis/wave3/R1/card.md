# REFEREE CARD · A303656 · W3-R1

**Verdict — ACCEPT WITH TWO WRITTEN REPAIRS.** The frozen #197 → #208 → #212 transfer, including its #166 numerical input, is **PROVED using FINITE COMPUTATION**. The separate triage V transfer and its (Q.15) squared-error estimate are **PROVED**. No mathematical obligation remains in the assigned audit. Full referee report (original conversation attachment; not vendored)

**Accepted #212 theorem.** Let \(E\) be the set of integers \(n>1\) having no representation \(n=a^2+b^2+3^c+5^d\) with \(a,b,c,d\in\mathbb Z_{\ge0}\). For real \(X\), let \(I_X=(X,2X]\cap\mathbb Z\). For each \(b\bmod216\), put \(I_{X,b}=\{n\in I_X:n\equiv b\bmod216\}\). Then
\[
\boxed{\displaystyle
\forall b\bmod216,\qquad
\limsup_{X\to\infty}\frac{|E\cap I_{X,b}|}{|I_{X,b}|}
\le\frac{664964}{10^9},
\qquad
\limsup_{X\to\infty}\frac{|E\cap I_X|}{|I_X|}
\le\frac{664964}{10^9}.}
\]
The denominators are exactly \(\lfloor(2X-b)/216\rfloor-\lfloor(X-b)/216\rfloor\) and \(\lfloor2X\rfloor-\lfloor X\rfloor\), respectively. Each cell uses a phase chosen from \(b\) alone, with one exponent pair shared across all prime coordinates. The proof takes \(X\to\infty\) at fixed \(t>0\), then \(t\downarrow0\). [#197 `9fdecea`][197] · [#208 `44bbb5b`][208] · [#212 `6a01fb2`, cell comparison and integer limit][212]

**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
\[
q_X\le2(\log X)^{1/4},\qquad
\|Z_X-f_{q_X}\|_{2,X}^{\,2}\ll_\epsilon\frac{\log\log u}{\log u},
\qquad 0<\epsilon<25/96\ \text{fixed}.
\]
Here \(Z_X\) averages over \(3^c+5^d\le X/2\). Its first admissible integer window has \(X=\lceil\exp(2^{48})\rceil,\ Y=3,\ q_X=12\). In #208’s separate family \(Q=\operatorname{lcm}(1,\ldots,\max(1,\lfloor\sqrt u\rfloor))\), the cell condition \(216\mid Q\) first holds at \(u=729\). Both thresholds establish parameter eligibility. A numerical physical onset, exact exceptional density, and the every-integer conjecture remain unresolved. [V custody][cust] · [V (Q.1)][q1] · [V (Q.14)–(Q.15)][q2] · [#208 modulus][208]

**Two written repairs — FIXABLE → VERIFIED.**

1. **#197, real prefix.** For \(0<Y<1\), the positive prefix \(S_+(Y,h)\) is empty and its error against \(Y\gamma(h)\) is at most \(\gamma(h)\ll1+\log(2h)\). This case occurs at \(X=9/4,\ t=4,\ Y=2X-t=1/2\). The translated window separately retains \(\mathbf1_{X<t\le2X}r(h)\), since \(r(0)=1\). At \(X=2,\ s=2,\ t=4\), both positive prefixes vanish and that term gives the exact sum \(4\). [#197, lines 12–20][prefix]
2. **#166, logarithm premise.** To infer \(\log(10^7)>16\) from the driver’s rational test \((2719/1000)^{16}<10^7\), supply \(e<\sum_{k=0}^{6}1/k!+(1/7!)/(1-1/8)=31967/11760<2719/1000\). This justifies the factor \(513/512\) in the infinite remainder starting strictly above \(10^7\). [#166 `e758a42`, sharp remainder and driver][166]

**Finite receipt.** All 3,802 rows through 35803 were checked for all 36 fixed phases. The driver uses the exponential majorant \(10769/9040\). Conditional Jensen gives \(\mathbb E(1/S_{35801}^\phi)\le\mathbb E(1/S_{35803}^\phi)<10769/9040\) for each fixed phase. Both coefficient implementations replayed all 660,776 rows in \(35801<p\le10^7\), including 35803. Those enclosures and the proved infinite remainder yield #212’s stated rational cap. [#166 receipt fields][fields] · [#212 final arithmetic][rounding]

**Shortest replay.** From the extracted W3-R1-replay.zip (original conversation attachment; not vendored) directory, with Python 3.11+ and assertions enabled:

```sh
python3 checks/transfer_round1_check.py
python3 frozen/166/replay_665.py
python3 frozen/212/verify.py
```

**Timing.** The completed audit recorded **69 minutes 4 seconds** of elapsed intervals. The platform does not meter net research time, so 90 substantive minutes cannot be certified.

[197]: https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md#L3-L36
[208]: https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md#L3-L30
[212]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L17-L41
[cust]: https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/SOURCE_CUSTODY.md#L51-L61
[q1]: https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=20
[q2]: https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=24
[prefix]: https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md#L12-L20
[166]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/replay_665.py#L19-L46
[fields]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/independent_extension35803_check.py#L132-L138
[rounding]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/verify.py#L59-L64
