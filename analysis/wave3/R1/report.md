# Wave 3 R1: transfer referee report

**W3-R1 final verdict — TARGET REACHED.** The frozen sources support the upper limiting exceptional fraction \(\boxed{664964/10^9}\) for the original \(3,5\) problem, both in the whole dyadic window and **within every fixed residue class modulo 216**. The proof is unconditional and uses the finite computations specified below. Two short justifications missing from the written argument are supplied in the report. No mathematical obligation remains for the assigned transfer theorem. [Frozen #212, statement and return to integers][p212]

W3-R1-final-referee-report.md (original conversation attachment; not vendored) · W3-R1-replay.zip (original conversation attachment; not vendored)

The report contains the proofs, a claim-by-claim verdict, 42 pinned references, and the exact rational receipts. The archive contains the report, four independent referee checks, the frozen source programs, both compressed certificate witnesses, and the observed outputs. All eight replay commands passed.

## The exact physical conclusion

Let \(E\) be the integers \(n>1\) for which \(n=a^2+b^2+3^c+5^d\) has no solution in four nonnegative integers. For real \(X\), put \(I_X=(X,2X]\cap\mathbb Z\). For \(b\bmod216\), its actual cell cardinality is
\[
K_b(X)=
\left\lfloor\frac{2X-b}{216}\right\rfloor-
\left\lfloor\frac{X-b}{216}\right\rfloor .
\]
Then
\[
\forall b\bmod216,\qquad
\limsup_{X\to\infty}
\frac{\#\{n\in E\cap I_X:n\equiv b\bmod216\}}{K_b(X)}
\le\frac{664964}{10^9}.
\]
Weighting the 216 fractions by their actual cell sizes gives the same whole-window bound. Dyadic decomposition also gives that cap for ordinary upper asymptotic exceptional density. The density-one conclusion remains conditional on positivity almost everywhere of the limiting Gaussian profile. [#212, lines 31–41][return] · [#50, V handoff][handoff]

| Frozen input | Referee disposition |
|---|---|
| Triage V on main `21ca85cc4eb2058ea165ceedabeb60425532a54d` | **VERIFIED · PROVED.** Fixed-modulus weighted transfer, uniform Q1 and the Q2 squared-error rate hold on V’s closed integer window. The authenticated PDF is the reconstruction. The unavailable earlier R1-b/R1-c manuscript has no line-by-line verdict. [V custody][cust] · [V Q1][vq1] · [V Q2][vq2] |
| #197 `9fdecea` | **FIXABLE → VERIFIED · PROVED.** The physical second moment includes equal-value exponent multiplicities, composite divisors, both clipped endpoints and the residual-zero term. The omitted real-prefix case has an elementary repair. [#197, lines 3–36][p197] |
| #208 `44bbb5b` | **VERIFIED · PROVED.** The Gaussian conductor energy equals the physical second moment. Using the actual residue-class weights gives vanishing mean-square error on the prescribed growing modulus. [#208, lines 3–30][p208] |
| #212 `6a01fb2` | **VERIFIED · PROVED.** A phase selected from the low cell and one exponent pair shared across all rows give the required one-sided terminal comparison. The cell denominator and the order of limits are essential. [#212, lines 5–41][p212] |
| #166 `e758a42` | **VERIFIED · FINITE COMPUTATION + PROVED.** The 35803 inverse-moment certificate, downward Jensen step, finite coefficient interval, and infinite analytic remainder provide the numerical input used by #212. [#166, lines 10–33][p166] · [Final driver][driver] |

### The repaired real prefix and the physical-to-Haar transfer

For two label values \(s<t\le2X\), write \(h=t-s\) and \(S_+(Y,h)=\sum_{1\le j\le Y}r(j)r(j+h)\), where \(r\) counts signed, ordered squares and \(r(0)=1\). The exact half-open-window identity is
\[
\sum_{n\in I_X}r(n-s)r(n-t)
=S_+(2X-t,h)-S_+(X-t,h)+\mathbf1_{X<t\le2X}r(h).
\]
For **\(0<Y<1\)** the positive prefix is empty. Its discrepancy from \(Y\gamma(h)\), the proposed main term, is at most \(\gamma(h)\ll1+\log(2h)\), absorbed by the uniform error. The case actually occurs at \(X=9/4,t=4\), where \(2X-t=1/2\). A separate endpoint check is \(X=2,s=2,t=4\): both prefixes vanish and the original sum is **4**. Chamizo’s fourth range is also needed because #197 allows \(h>Y\). [#197, endpoint formula and application][prefix]

Three further checks carry this correlation into #208. A value of multiplicity \(m_s\) has diagonal weight \(m_s^2\); the full normalized diagonal is \(O(1/\log X)\). The divisor tail treats the incomplete-period error separately on smooth moduli and on divisors of each actual nonzero difference. Finally, Parseval gives conductor weights \(1,0,4\) for odd conductors, conductors \(2\bmod4\), and multiples of 4. Absolute Möbius rearrangement recovers exactly the two physical coefficients \(4\) and \(24\). This pays for the mixed-moment identity **before** any threshold for zero is introduced. [#197, divisor and diagonal argument][divisor] · [#208, energy identity][energy]

### The cell comparison and the inverse-moment receipt

Fix the phase \(\phi=(c\bmod2,d\bmod18)\) from \(b\bmod216\) alone. Its exponent mass is \(1/36\), and the selected low kernels are \(2\) and \(4/3\) at all depths at least three. Conditional on the phase, the exponents are \(i+2U,j+18V\), with the same \(U,V\) used at every prime. Upper targets remain independent and uniform after conditioning on the low cell. Restricting the finite Gaussian integral to surviving exponents, then taking the limit, gives
\[
H^-\ge\frac{2}{3\pi^2}S_\infty^\phi
\quad\text{almost surely on the cell},\qquad
\lambda(H=0\mid b)\le\Pr_{166}(S_\infty^\phi=0).
\]
Here \(H^-\) is the Gaussian profile projected to the nonsplit target coordinates. The proof gives equality of the two **Gaussian** zero sets up to null sets. Its comparison with the survivor zero event is one-sided. A native control through 19 gives survivor mass \(75/136\) with shared exponents and \(10/17\) under independent row redraws. [#212, phase and kernel comparison][phase]

**The 35803 receipt distinguishes a bound from an evaluated mean.** The replay covered all **3,802 primes** and all **36 fixed phases**. The four exceptional blocks have all-target survivor floors \(133/529,\ 115/361,\ 2/289,\ 5/169\). The checker prints `inverse_moment_upper = "6/5"` and `exponential_majorant = "10769/9040"`. The final driver reads the latter. Exact rational costs and the exponential-series bound prove
\[
\forall\phi,\qquad
\mathbb E(1/S_{35801}^\phi)
\le\mathbb E(1/S_{35803}^\phi)
<10769/9040.
\]
The direction follows from \(S_{35801}^\phi=\mathbb E(S_{35803}^\phi\mid\mathcal F_{35801})\) and convexity of \(1/x\). The positivity certificate holds for every target on the finite panel. The reciprocal bound is an expectation for each phase fixed before observing upper targets. [#166, certificate output fields][fields] · [#166, driver lines 19–23][driver]

### The finite interval, infinite remainder, and final rounding

The coefficient calculation covers **\(35801<p\le10^7\)**, starting with 35803. Both published implementations replayed 330,484 inert and 330,292 split rows. Their inputs justify the upward roundings \(11597226/10^{12}\) for the finite coefficient and \(339970117/10^9\) for the split-product ratio. The scan through \(10^7\) certifies coefficients. The all-target survivor certificate ends at 35803. [#166, coefficient updates][integer] · [#212, rational inputs][rounding]

The infinite remainder begins **strictly above \(H_0=10^7\)**, on \((H_0,2H_0]\). At every dyadic block the proof uses the all-prime bound \(\pi(2P)-\pi(P)<7P/(5\log P)\). It keeps the integer rounding in \(j=\lfloor\sqrt{7P/22}\rfloor\). The Mertens-product estimate applies for \(x\ge286\). The report also supplies the elementary bound \(e<31967/11760<2719/1000\) needed to turn the driver’s rational power check into \(\log H_0>16\). These steps justify the sharpened remainder actually used by the final driver. [#166, sharpened remainder][p166]

After multiplying the finite and infinite coefficient bound by \(10769/9040\), the exact slack below the advertised cap is
\[
\frac{3414083146721642863983}
     {23526316282390358720000000000000}>0.
\]
Thus #212’s rational ceiling follows from #166’s underlying enclosures. The coarser headline \(<665/10^6\) alone would not establish it. [#212, final rational comparison][rounding]

### What the starting parameters establish

V Q2 first satisfies its own \(Y\ge3\) hypothesis at integer \(X=\lceil\exp(2^{48})\rceil\), with \(Y=3\) and \(q=12\). Its squared-error rate is \(O_\epsilon(\log\log u/\log u)\), \(u=\log\log X\). On #208’s different modulus family, \(216\mid Q(X)\) first holds at \(u=729\), and the required \(Q(X)\le(\log X)^{1/8}\) holds there. [V Q2, printed p. 23][vq2] · [#208, modulus family][p208]

**Neither initialization certifies the exceptional fraction in that window.** The physical proof first takes \(X\to\infty\) at fixed threshold \(t>0\), then \(t\downarrow0\). A numerical onset would require bounds for both mean-square errors divided by \(t^2\), the residue discrepancy, and the conditional Haar mass \(0<\pi H\le2t\). There is a precise distinction here: the strict rational slack proves that **some** \(X_0\) exists after which all 216 cells satisfy the advertised cap itself. The audit supplies no numerical \(X_0\). Exact exceptional density, the converse from positive Haar zero mass, and the every-integer conjecture remain open. [#212, return to integers][return]

### Short replay and time accounting

After extracting the archive, run from `W3-R1-replay/` with Python 3.11 or later and assertions enabled:

```sh
sha256sum -c SHA256SUMS
python3 checks/transfer_round1_check.py
python3 checks/transfer_round3_check.py
python3 checks/transfer_round4_check.py frozen/166
python3 frozen/166/replay_665.py
python3 frozen/212/verify.py
```

The full #166 driver took **43.689 seconds** in the final staging run. All eight Python checks, including the #197 and #208 controls and the separate divisor/energy check, took **47.358 seconds** in total. The recorded wall-clock intervals across the lane reached **69 minutes 4 seconds** at the report checkpoint. The replay runtimes are included in those intervals. The platform does not meter net mathematical research time, so I cannot certify 90 substantive minutes.

[p212]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L3-L41
[return]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L31-L41
[handoff]: https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md#L12-L31
[cust]: https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/SOURCE_CUSTODY.md#L51-L61
[vq1]: https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=20
[vq2]: https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=24
[p197]: https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md#L3-L36
[prefix]: https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md#L12-L20
[divisor]: https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md#L22-L36
[p208]: https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md#L3-L30
[energy]: https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md#L21-L30
[p166]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L10-L33
[driver]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/replay_665.py#L19-L46
[phase]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L17-L29
[fields]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/independent_extension35803_check.py#L132-L138
[integer]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/explicit_native_tail_independent.py#L65-L87
[rounding]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/verify.py#L59-L64
## Portable replay and provenance

This archive contains the saved referee response and final card. The supplementary files from the web conversation are not vendored here. The independent numerical replays are preserved in the frozen heads of [X2 #3723](https://github.com/Samsen879/a303656/tree/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a) and [X5 #3725](https://github.com/Samsen879/a303656/tree/9d78cf8cc177790d847ec9266b3ff837cdcc1cef). Run their documented checks first, and review the pinned source proofs separately. The root independently repeated the endpoint control (translated sum = 4) and exact rational comparisons for the logarithm repair. The analytic audit is not claimed to be independently machine-verified.
