# Effective whole-window onset at L=604 from a layer-dependent reservoir guard

For every real \(X\ge 2^{604\cdot2^{50}}\), the density on \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Moment input | Cap at \(L=604\), ppm | Prior joint cap at \(L=1500\), ppm |
|---|---:|---:|
| Safe \(K_{42}<2/3\) | **224.204412266320** | 224.202812592282 |
| Physical \(K_{42}<277/1000\) | **224.204023823403** | 224.202580241489 |

This advances the onset with **looser numerical caps**. I ran the assembled guard, both complete tails, the \(2^{28}\) direct scan, and both exact scalers end to end.

### Reservoir guard

I reused the sealed 95-mark two-clock panel. The change is a layer-dependent bound for the size of its cyclotomic container.

At layer \(n\), with \(a=\operatorname{ord}_p3>H_3\), the full cofactor divides \(L_{3^a}(n)\). Adjoin the frozen low primes and the 95 marks to get the containing integer \(M\). Let \(S(n)=\sum_{j\le n}\varphi(j)\), let \(B=26619\,\overline{\log2}\) bound the log of the adjoined product, and use directed upper logarithms. The cyclotomic product gives
\[
\log M\le a\log3\,S(n)+n+B.
\]
The error in each cyclotomic logarithm is bounded by
\(\sum_{j\ge1}-\log(1-3^{-aj})<1\). Since \(S(n)\ge n\), the required upper endpoint is
\[
\log\log M
 \le \log a+\log S(n)+\eta(n),\qquad
\eta(n)=\log\!\left(\overline{\log3}+\frac{1+B/n}{H_3}\right).
\]
The lower endpoint still comes from \(3^{an}-1\mid M\), giving \(\log M>(2197/2000)H_3n\). Thus the sealed coefficient uses \(\alpha\eta(n)\) in place of \(\alpha/10\), retaining the directed reciprocal-log correction. Since \(\eta(n)\) decreases, the analytic tail of the layer sum uses \(\eta(N+1)\) for all \(n>N\). This permits the smaller reservoirs in the inherited subgroup and cyclotomic domain \(H_3,H_5\ge10^6\). The positive marked layers, fifth kernel, and complete higher-power union remain included. [Sealed two-clock proof and replay](https://github.com/Samsen879/a303656/pull/2471)

### Exact lattice boundary

The new point uses
\[
 Z=26761\cdot2^{43},\qquad H_3=3500^2,\qquad H_5=1800^2,\qquad
 Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5)).
\]
With \(C_0=(693147/10^6)\,604\cdot2^{50}\), the directed lattice slack
\[
 C_0/2-\frac{1001}{1000}Z-\frac{167}{500}H_3^2
 -\frac{49}{100}H_5^2-230\log2
\]
is **greater than \(2{,}168{,}792{,}254{,}022\)**. The former sufficient guard with \(H_3\ge10^8\) exceeds the available budget by more than \(3{,}273{,}761{,}619{,}630{,}588\), even with the base-5 charge and endpoint reserve removed and \(Z\) replaced by a lower proxy.

There is also an obstruction for the **actual** modulus at \(L=603\) within this lattice architecture. Directed logs give
\[
 Z_-=26760\cdot2^{43}<e^{40}<26761\cdot2^{43}.
\]
For any admissible \(\log Z>40\), the frozen prime bound at \(Z\) gives
\[
 \log Q\ge\log q_Z\ge\theta(Z)>
 \frac{9999}{10000}Z>
 \frac{9999}{10000}Z_->
 603\cdot2^{49}\log2.
\]
The last comparison has certified excess greater than \(64{,}985{,}604{,}126{,}676\). Thus \(Q<\sqrt X\) already fails at that onset, independently of overlap between the reservoirs. **\(L=604\) is the first integer grid point for the \(\log Z>40,\ Q\supseteq q_Z,\ Q<\sqrt X\) architecture.** [Frozen prime and lattice inputs](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-292)

### Complete receipt

| Check | Exact result |
|---|---:|
| Complete tail ceilings, atanh / power, in \(10^{-24}\) units | 9564071723 / 9565409937 |
| Tail charged in \(10^{-24}\) units | 9565409938 |
| Direct signed payments, safe / physical, in \(10^{-18}\) units | 304836763 / 196502086 |
| Once-rounded total payments, safe / physical, in \(10^{-18}\) units | 2827259910 / 2438816993 |
| Retained depths at \(5,17\) | 24, 14 |
| Terminal anchor tags and inherited upper tags | \((1814,753,692)\le(1887,960,904)\) |

The final numerators over \(10^{18}\) add the frozen head `224201585006408` and two endpoint and normalization units to the total payments. The full inert \(Q_I\) is computed from this \(Q\) by the original rule. Every integral label \(\sigma\) retains its multiplicity and its two shifted endpoints \(X-\sigma,2X-\sigma\). Their floor difference is exactly \(\lfloor2X\rfloor-\lfloor X\rfloor\). The endpoint envelopes are evaluated at \(L=604\) and frozen on the corresponding real half-line. The scalers print the borrowed branch identifier `61`, with its length set exactly to \(\ell(61)=604\cdot2^{50}\). [Frozen physical transfer and scalar inputs](https://github.com/Samsen879/a303656/tree/b47e67001f17c4e5400e8b85d1ca285d15ec04dc/analysis/native-whole-window-s61-raw-and-terminal-refinement)


## Reproduction

Run `python3 -B replay604.py /path/to/analysis/research-index` with the [exact evidence branch](https://github.com/Samsen879/a303656/tree/8ea15c75675c5dc7457be1116285949ed059e330/analysis/research-index), which contains the checked `wave-309` and `wave-313` sources. Optional final arguments `guards`, `tail`, `low`, `scalars` replay individual stages. The exact source hashes are enforced by the driver. `root-receipt.txt` records the independently repeated physical guards, both directed tail meshes, all 7,313,707 inert-prime orders in the direct scan, and both complete scalers. This is an earlier onset at a looser cap, not a tightening of [#2478](https://github.com/Samsen879/a303656/pull/2478) or a pointwise solution.
