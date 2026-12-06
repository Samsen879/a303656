# Signed cancellation on a native Gap-24 proportional-harmonic crossing family

Frozen main: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Companion to [the absolute-Gram crossing barrier #3661](https://github.com/Samsen879/a303656/blob/dfb83b9b3512e77bf84b1c21252cd0271922e328/analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md). The new sum is over the stated original **row-pairs and harmonic subfamily**, not a bound on the full exact-norm Gram or signed original geometric sum.

There is a signed saving on an explicit native crossing subfamily at \(B=X^{2/5}\). Keep the harmonics \((h,h')=(3M\ell,4M\ell)\), with \(M=216\cdot13^2\) and \(\ell\) in a full dyad of size \(L\asymp (B\sqrt X/H)/M\). For the row pairs below, the signed Gram sum over \(\ell\) is smaller than its entrywise-absolute counterpart by \(O(X^{-1/6})\). This compares the actual endpoint-paired modes, including both radial branches and the original four-disk average.

### Native crossing family

Use the unimodular chart \(u=(2,3)\), \(v=(1,1)\), and take primitive rows
\[
 r=wu+5v,\qquad r'=w'u+7v,\qquad
 w\equiv6\pmod{5M},\qquad w'\equiv8\pmod{7M}.
\]
Write \(Q=\|r\|^2\), \(R=\|r'\|^2\). Take \(B/\sqrt{13}\le w\le6B/(5\sqrt{13})\) and impose
\[
 \frac12\frac{Q^2}{X}
 \le R-\frac{16}{9}Q
 \le\frac35\frac{Q^2}{X}.
\]
Both rows lie in the original angular and norm block. For each \(w\), the allowed \(w'\)-interval has length \(\asymp B^3/X\), so the family contains \(\asymp B^4/X\) row pairs. Their first-derivative crossing is at
\[
 4m_*+48=\frac{9(R^2+576)-16(Q^2+576)}{9R-16Q},
 \qquad X/2<m_*<3X/4.
\]

For a row \(wu+tv\) with \(w\equiv1\bmod t\), the determinant-\(24\) top rows include
\[
 A=(24+ts)v+\left(ws+\frac{24(w-1)}t\right)u,\qquad s\in\mathbb Z.
\]
Thus the exact inverse-dot phase satisfies
\[
 \frac{D_Q}{Q}\equiv\frac{24}{t}
    -\frac{24\langle u,r\rangle}{tQ}\pmod1.
\]
The congruence is valid for every compatible top sheet. Taking \(h\in M\mathbb Z\) makes the phase independent of the choice of lift modulo \(MQ\); it retains the full residue modulo \(Q\). The seeds \(s=-905,-203\) for \(t=5\), and \(s=-1031,-595\) for \(t=7\), give phases \(73,181\), respectively, and \(v_{13}(4m)=1\) on their original sheets.

### Cancellation before the start integral

Put
\[
 f_Q(m)=Q^{-1/2}\sqrt{4m+48-Q-576/Q}.
\]
Combining the radial branches and Fourier signs gives a real principal mode with arithmetic factor \(\cos(2\pi a\ell D_Q/Q)\), for \(a=3\) on the first row and \(a=4\) on the second. Keep the literal smoothed endpoint differences in the product and expand it. Each difference-phase term then has \(\ell\)-phase
\[
 \sigma\frac{3D_Q}{Q}+\tau\frac{4D_R}{R}
 +3f_Q(m_1)-4f_R(m_2),\qquad \sigma,\tau\in\{-1,1\},
\]
where \(m_1,m_2\) are the actual levels on the two smoothing rays at \(Z\) or \(Z+H\).

Uniformly on the original starts and rays, the last difference is \(O(B/\sqrt X)\). The norm selector gives \(3/\sqrt Q-4/\sqrt R=O(B/X)\), and moving either physical level by \(O(H)\) costs only \(O(H/(B\sqrt X))\). The arithmetic part tends to \(\sigma\,2/5+\tau\,5/7\), whose distance from an integer is at least \(4/35\). Thus every one of the four difference-phase sums has bounded geometric partial sums **before the start integral**. Abel summation against the actual two sawtooth coefficients gives \(O(F_0^{-2})\) per row pair, where \(F_0=B\sqrt X/H\).

For the sum-phase terms, the normalized integral on the original hard start interval is \(O(B/(\ell\sqrt X))\) by the first-derivative test. Their total is \(O(F_0^{-2}B/\sqrt X)\). This proves the signed \(O(F_0^{-2})\) bound for a pair, with both physical endpoints intact.

For comparison, the entrywise-absolute sum on these **same** pairs is \(\gg L F_0^{-2}\Lambda^{-1/2}\), where \(\Lambda=F_0B/\sqrt X\). The exact crossing is nondegenerate, so stationary phase gives the \(\Lambda^{-1/2}\) factor. On \(\ell\equiv0\bmod35\), both arithmetic cosines tend uniformly to \(1\). The real stationary factor is bounded away from zero on a positive proportion of these multipliers, since its phase step is \(\asymp B/\sqrt X\) and its total span is \(\asymp\Lambda\to\infty\). Hence the ratio is \(O(\Lambda^{1/2}/L)=O(X^{-1/6})\). Over the selected family the signed bound is \(O(X^{2/15})\), against an absolute comparison of size at least \(X^{3/10}\).

### Exact replay

I checked eight native phase-and-branch atoms, the exact crossing, and all four separated inverse-dot phases. The offline standard-library replay checks these identities and the exponents.




The saving is for the stated off-diagonal crossing subfamily of the native principal comparison. It leaves other harmonic ratios and row families open, and gives no pointwise or full signed Brun conclusion. 

### Uniformity and replay

For the displayed strip, the ratio and difference of the norms give (4m_*+48=(112/81+o(1))Q^2/(R-(16/9)Q)), yielding a compact interior crossing. The nondegenerate phase after dividing by `Lambda` has uniformly bounded derivatives, as in the fixed-head crossing analysis above. The amplitude of each nonzero principal Vaaler coefficient is comparable to `1/F0` on the indicated fixed dyad, since the ratio of these harmonics to degree `floor(X^(1/4))` tends to zero. Its first derivative in the real harmonic parameter is `O(F0^-2)` (the cutoff factor is smooth near zero). Therefore the product on the `ell`-dyad has supremum plus total variation `O(F0^-2)`, as used in Abel summation. Compatible sheets give the same phase at these harmonics and known seeds ensure positive multiplicity; row calculations are before any merging of distinct angular rows at a norm. The result holds for either original phase separately, with constants allowed to depend on the fixed dyad and physical smoothing parameters. In the lower comparison, choose the fixed dyad scale sufficiently small so the endpoint amplitudes give nonvanishing small argument perturbations of the real stationary term. Using a compact interior set of good stationary cosines then survives those perturbations.

Run `python3 -I -B replay.py | cmp - replay.out`. The replay does not evaluate the asymptotic Gram integral.
