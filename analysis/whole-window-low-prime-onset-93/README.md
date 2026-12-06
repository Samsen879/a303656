# Effective whole-window onset L=93 with a lower prime-height guard

The result is a strict cap for every real X at its own onset, not a pointwise conclusion. Compare with the tighter but later [L=604 proof #2481](https://github.com/Samsen879/a303656/pull/2481).

For every real \(X\ge 2^{93\cdot2^{50}}\), the density of the original A303656 exception set on \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Moment input | Cap at \(L=93\), ppm | Cap at \(L=604\), ppm |
|---|---:|---:|
| Safe \(K_{42}<2/3\) | **224.211827790019** | 224.204412266320 |
| Physical \(K_{42}<277/1000\) | **224.210709441201** | 224.204023823403 |

The 93 row advances the onset with looser caps. The assembled replay passed the physical guards, both complete tails, the exact \(2^{28}\) scan, and both scalers.

### Low-height prime input

Let \(D=8\cdot10^9\) and \(M=5040\). BMOR Theorem 1.2 gives the absolute per-class \(\theta\)-error \(x/(840\log x)\) for reduced classes modulo \(M\), for every \(x\ge D\). Thus for a set of \(k\) reduced classes and \(y\ge Z\ge D\), the log-mass bound \(u_k y-\ell_k Z\) is valid with
\[
u_k=k\left(\frac1{1152}+\frac1{840\underline{\log Z}}\right),
\qquad
\ell_k=k\left(\frac1{1152}-\frac1{840\underline{\log Z}}\right).
\]
The lower slope is positive since \(\log D>22\). These slopes use the same class set at both endpoints. [BMOR Theorem 1.2 and the constants following it](https://arxiv.org/pdf/1802.00085#page=5)

The **full-set slope** needs its own input. At \(Z=2^{55}\), summing the generic errors for all 1152 classes gives a relative error allowance exceeding \(1/30\). That calculation cannot certify the \(10^{-4}\) full-set allowance. Instead BMOR’s explicit modulus-4 entry gives \(c_\theta(4)<1/2000\) and an onset below \(D\). Sum the two odd classes, then add \(\log2\) for ordinary \(\theta\), or subtract \(\log105\) for the full reduced set modulo 5040. The exact check
\[
\frac{2}{2000\cdot22}+\frac5D<\frac1{10000}
\]
certifies the original full-set slopes \(u=1.0001,\ \ell=0.9999\) throughout this lower domain. The proper class sets still use modulus 5040. [BMOR modulus-4 table](https://arxiv.org/pdf/1802.00085#page=5)

This also preserves the fifth-kernel payment. Abel summation with the lower endpoint retained gives
\[
\sum_{p>Z}\frac{\log p}{p^2}\le \frac{2u-\ell}{Z}.
\]
The coefficient required by the inherited cofactor bound is at most
\[
\frac{15}{37}\frac{D}{D-1}
\left(\frac{297}{250}+\frac{86}{125\cdot22}\right)
\frac{10003}{10000}<\frac12.
\]
Hence the fifth kernel is paid by \(19/(4Z)\). The retained-power union keeps its original formula and full lifted-order condition. [Frozen cofactor and retained-power proof](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-292)

### Whole-window transfer

The point uses
\[
 Z=2^{55},\qquad H_3=4850^2,\qquad H_5=2700^2,\qquad
 Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5)).
\]
The joint capacity/LCM panel is unchanged. Its containing-integer coefficient uses the layer-dependent log-log correction from the 604 proof.

The lattice guard retains \(\log q_Z\le1.001Z\). At this \(Z\), ordinary \(\theta\) above and the inherited global bound \(\theta(t)\le1.02t\) pay the prime-power contribution by
\[
\frac{\log q_Z}{Z}
 \le 1.0001+1.02(2^{-27}+60\cdot2^{-36})<1.001.
\]
The exact lattice slack exceeds **\(13{,}586{,}337{,}792{,}767\)** after the \(230\log2\) reserve. The retained depths at \(5,17\) are **23,13**, with both first omitted powers checked against the full reservoirs. The terminal tags are \((1727,783,729)\le(1887,960,904)\). The inert-prime Abel error remains below \(0.00004\), and the raw-smooth monotonicity check already holds at \(\log Z=38\). These checks retain the full \(Q_I\) and the real-half-line transfer. Every integral label \(\sigma\) keeps its multiplicity and the two endpoints \(X-\sigma,2X-\sigma\). Their floor difference is exactly \(\lfloor2X\rfloor-\lfloor X\rfloor\). [Frozen physical transfer and norm envelopes](https://github.com/Samsen879/a303656/tree/b47e67001f17c4e5400e8b85d1ca285d15ec04dc/analysis/native-whole-window-s61-raw-and-terminal-refinement)

There is a scoped obstruction at \(L=92\). With the retained physical guard \(Z\ge2^{55}\) and compulsory \(q_Z\mid Q\), the new prime lower bound gives
\[
\log Q\ge\theta(Z)>0.9999\cdot2^{55}
 >92\cdot2^{49}\log2.
\]
The last comparison has directed excess greater than **\(126{,}134{,}222{,}311{,}256\)**. Thus \(Q<\sqrt X\) fails at that onset within the retained physical architecture. Extending the AP estimate alone cannot remove this remaining \(Z\)-floor obstruction.

| Receipt | Exact result |
|---|---:|
| Complete tail ceilings, atanh / power, in \(10^{-24}\) units | 31405524961 / 31326436893 |
| Tail charged, in \(10^{-24}\) units | 31405524962 |
| Direct signed block, safe / physical, in \(10^{-18}\) units | 985105320 / 635014928 |
| Once-rounded payment, safe / physical, in \(10^{-18}\) units | 10242783609 / 9124434791 |

Both scalers give the final numerators by adding the frozen `224201585006408` and two reserve units to the once-rounded payment. In the receipt, `61` is the inherited branch identifier. Its length is set to \(93\cdot2^{50}\).


### Independent full-set slope check

For this actual point \(Z=2^{55}\), the sharper modulus-4 table entry is not needed. The verified general BMOR \(1/840\) error for the two odd classes gives a relative ordinary/full-reduced-set allowance at most
\[
2/(840\cdot38)+5/2^{55}<10^{-4}
\]
throughout \(x\ge Z\), since \(\log Z>38\). The constant 5 covers either including prime 2 or removing 3,5,7. Proper reduced class sets retain the original modulo-5040 estimate. This is an independent derivation of the full-set slope for the actual onset, not an extension of that simplification to all \(x\ge 8\cdot10^9\).

### Reproduce

Use Wave 309/311 from the [sealed evidence checkout](https://github.com/Samsen879/a303656/tree/8ea15c75675c5dc7457be1116285949ed059e330/analysis/research-index). The exact Wave 314 replay input is also provided as base_replay.py, with its original verified SHA-256 pinned by the wrapper. Run `python3 -B replay93.py /path/to/analysis/research-index` with that tree. Stages guards, tail, low, and scalar are also selectable. The replay SHA-verifies its input; the root receipt independently reproduced both directed tails, the direct scan and both cap ledgers. The L=92 obstruction is confined to the retained physical floor \(Z\ge2^{55}\).
