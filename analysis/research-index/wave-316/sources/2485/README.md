# Split terminal and anchor cutoffs for effective onset L=2

Both complete directed tails, both exact scalers, the original physical guards and the 2^28 direct scan passed an independent local replay. The claim uses the exact original integer-window denominator and deliberately loosens the cap at the earlier onset.

Using the frozen physical inputs, the full replay gives the following strict bounds for every real \(X\ge 2^{2^{51}}\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\).

| Moment input | Strict cap |
|---|---:|
| Safe \(K_{42}<2/3\) | **224.426685865578 ppm** |
| Physical \(K_{42}<277/1000\) | **224.416924055231 ppm** |

This advances the onset with looser caps than the \(L=93\) candidate. Both directed complete-tail evaluations, the full \(2^{28}\) low-degree scan, and both exact window scalers passed.

### What the \(2^{55}\) guard was protecting

The raw square uses the complete low-prime deep-power theorem at \(Z\ge3^{31}\), Euler bounds at \(\log Z\ge32\), and physical length and lattice inequalities. The separate diagonal guard at \(c\ge2^{55}\) was used to certify coefficient \(7\). The same coefficient already follows at \(c\ge2^{50}\), since the relevant expression decreases and at that endpoint is bounded by
\[
\left(1+\frac{20\cdot37^2}{9\cdot2^{50}}\right)
 \left(32+\frac{240}{2^{50}}\right)
 \frac{50}{27}\left(\frac{50}{157}\right)^2
 <\frac{61}{10}<7.
\]
This keeps the actual repeated-label contribution. The raw projection uses the full primary part of \(Q\) at every retained prime. Since \(v_p(Q)\ge v_p(q_Z)\), the existing marked low union still bounds every omitted low power and its mixed cofactors, including the \(p=11\) lift. [Raw bridge](https://github.com/Samsen879/a303656/tree/8ea15c75675c5dc7457be1116285949ed059e330/analysis/research-index/wave-308/sources/proofs/WEIGHTED_RAW_BRIDGE_CANDIDATE.md) · [Complete low-prime power bound](https://github.com/Samsen879/a303656/tree/8ea15c75675c5dc7457be1116285949ed059e330/analysis/research-index/wave-292/sources/LOW_PRIME_DEEP_TAIL.md) · [Diagonal derivation](https://github.com/Samsen879/a303656/tree/8ea15c75675c5dc7457be1116285949ed059e330/analysis/research-index/wave-309/sources/updates/wave-295/sources/hybrid-proof-wave294.md)

The genuine support requirement is the signed projection through its terminal cutoff. Freeze
\[
 Z=5\cdot2^{47},\qquad H_3=3600^2,\qquad H_5=2300^2,\qquad
 Q=\operatorname{lcm}\bigl(q_Z,L_3(H_3),L_5(H_5)\bigr),
\]
with the original \(Q_I=216\prod_{p\mid Q,\ p\ge7,\ p\equiv3\bmod4}p\). Put \(K=.334H_3^2+.49H_5^2=69{,}811{,}383{,}400{,}000\). At the old cutoff \(P=2^{50}\), the inert prime log mass in \((Z,P]\) exceeds
\[
 \frac{P-Z}{2}-\frac{P+Z}{840\cdot34}
 > K+1.4\cdot10^{14}.
\]
The two reservoirs can supply at most \(K\) of new prime log mass. Thus this literal \(Q_I\) **cannot** contain all primes needed for the old terminal projection.

Close the signed bands at \(P'=2^{49}<Z\). All inert primes through \(P'\) are in \(Q_I\), and the terminal band pays all remaining actual support. The inert reciprocal mass on that remainder is strictly below
\[
 \frac12\log\frac{\log Z}{49\log2}
 +0.00004+\frac{K}{Z\log Z}<\frac{47}{500}.
\]
The first two terms pay \((P',Z]\) by partial summation. The last pays every inert reservoir prime above \(Z\). The old posterior \(A_{50}\) still bounds the positive *anchor sum* above \(2^{50}\). Its grouped estimate below \(2^{50}\) is applied only to actual anchors, and all intermediate prime groups it reads lie below \(2^{24}\) and are retained. The anchor split and the terminal projection therefore need different cutoffs. The exact low-degree scan and separate marked transients stay in place. [Explicit prime progression input](https://arxiv.org/pdf/1802.00085#page=5) · [Anchor and terminal proofs](https://github.com/Samsen879/a303656/tree/8ea15c75675c5dc7457be1116285949ed059e330/analysis/research-index/wave-295/README.md)

### Finite-window checks

The exact marker depths are \((v_5(Q),v_{17}(Q))=(21,12)\). The first omitted powers have lifted orders exceeding both reservoir cutoffs for the applicable unit bases. The base-5 reservoir contains only \(5\)-units. For the lattice guard, \(\psi(Z)<1.001Z\) follows from the directed prime slope and the elementary bound
\[
 \psi(Z)-\theta(Z)<35\bigl(\sqrt Z+60Z^{1/3}\bigr).
\]
With \(C_0=(693147/10^6)2^{51}\), the directed lower slack \(C_0/2-1.001Z-K-230\log2\) exceeds **6,211,630,109,666**. Both literal axis lengths clear the original floor and transient margins. The parameters are fixed, the endpoint-valid signed bounds are frozen, and the raw bounds decrease for larger \(X\). Each integral shift \(\sigma\) retains both endpoints \(X-\sigma,2X-\sigma\), whose floor difference is exactly the original denominator. [Physical transfer](https://github.com/Samsen879/a303656/tree/8ea15c75675c5dc7457be1116285949ed059e330/analysis/research-index/wave-294/sources/physical-transfer-wave290.md)

| Replay quantity | Exact value |
|---|---:|
| Complete atanh / power tail ceilings, \(10^{-24}\) | 639833137094 / 638419522328 |
| Charged complete tail, \(10^{-24}\) | 639833137095 |
| Direct low signed, safe / physical, \(10^{-18}\) | 10755578423 / 6933277541 |
| Once-rounded complete payment, safe / physical, \(10^{-18}\) | 225100859168 / 215339048821 |

The final numerators add `224201585006408` and two reserve units to the once-rounded payments. The scorer’s printed `61` is the inherited branch identifier. Its actual logarithmic length in this run is \(2\cdot2^{50}\).

**Remaining boundary.** At integer \(L=1\), if \(Z\ge3^{31}\) and \(q_Z\mid Q\), then
\[
 \log Q\ge\theta(Z)>.9999\,3^{31}
 >2^{49}\log2+223\cdot10^{12}.
\]
Thus the raw lattice requirement \(Q<\sqrt X\) already fails at that onset. Going below \(L=2\) on this integer grid requires a proved raw interface below \(3^{31}\), a reference modulus that does not retain all of \(q_Z\), or a transfer that allows larger \(Q\). This obstruction concerns the certificate architecture.


## Reproduce

Use `python3 -B replay_L2.py /path/to/analysis/research-index` with the pinned Wave 309/311 dependencies. The exact Wave 314 base runner is provided as `base_replay.py`. The optional second argument selects guards, tail, low, or scalar.

For the actual Z above, the inherited general modulus-4 1/840 error for each odd class also suffices for the full-set allowance: 2/(840*34)+5/Z < 10^-4. This avoids using the sharper q4 table entry for this point.
