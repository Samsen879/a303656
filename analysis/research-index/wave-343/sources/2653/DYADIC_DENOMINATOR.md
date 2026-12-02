Both strict scalers passed at **\(X\ge 2^{207\,800\,000}\)**. The new transfer uses the full \(Q,Q_I\), the original mod-\(p\) survivor gate, and the literal exponent labels with multiplicity.

| Scaler | Strict exception ceiling in \((X,2X]\) | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **28.7368832835741250%** | `287368832835741250` |
| Safe moment | **28.7432894434745035%** | `287432894434745035` |

The denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\) for every real \(X\) in the half-line. This advances the onset by \(82{,}200{,}000\) in \(\log_2 X\). The later \(2^{290\,000\,000}\) onset retains its stronger physical and safe ceilings of **20.3805795756262130%** and **20.3858810181591795%**. 

### Denominator spacing changes the cutoff constraint

Write \(B=384928028\) for the certified upper bound on \(\log_2 Q\). The retained modulus contains \(q_Z=\operatorname{lcm}(1,\ldots,2^{26})\), whose bit length is \(96817986\). An exact sieve gives \(3\,957\,809\) primes through \(Z\), \(1190\) further prime powers through \(Z\), and \(6542\) primes below \(2^{16}\). Charge the divisor count of \(q_Z\) first. For \(2^{16}\le p\le Z\), each extra exponent in \(Q\) increases the divisor count by a factor at most \(3/2<p^{1/26}\). For \(p>Z\) the factor is at most \(2<p^{1/26}\). The small primes cost at most 29 extra bits each. Hence
\[
\log_2\tau(Q)
 \le 3958999+29\cdot6542+\frac{384928028-96817985}{26}
 =15229872.5<15230000.
\]
 · 

Let \(R_j\) be the part of either Gaussian profile with reduced Fourier denominators in \((2^j,2^{j+1}]\). Its frequencies are separated on the circle by at least \(\max(1/Q,2^{-2j-2})\). For any frequency set of spacing \(\delta\) on \(\mathbb Z/Q\), the geometric sum on the \(N=\lfloor2X\rfloor-\lfloor X\rfloor\) consecutive integers has off-diagonal magnitude at most \(1/(2N\|\theta-\theta'\|)\). Ordering the frequencies on either side bounds the absolute row sum by \(1+(1+\log Q)/(N\delta)\). Applying \(2|uv|\le |u|^2+|v|^2\) to the off-diagonal pairs proves the corresponding squared-norm bound.

The primitive Gaussian coefficient bound gives \(\|R_j\|_Q^2\le4T\,2^{-j}\) for \(T=2^{15230000}\). The spacing penalty then uses
\[
2^{-j}\min(Q,2^{2j+2})\le2\sqrt Q .
\]
Summing the block norms over \(j\ge d\) gives the following bound for the full high part above \(D=2^d\):
\[
\|R\|_{L^2(\mathcal A_N)}
 \le 2^{30}\sqrt{T\left(2^{-d}+\frac{2^{32+B/2}}{X}\right)}.
\]
Thus the restrictive scale in this estimate is \(B/2+\log_2 T\). The two spacing bounds meet near \(2^j=\sqrt Q/2\). This describes the largest envelope in the proof and supplies no lower bound on the actual Fourier energy.

### Joint choice of cutoff and polynomial period

Use \(d=60\,000\,000\). At \(\log_2 X=207\,800\,000\) the physical high norm is below \(2^{-52946}\). The raw low mixed term still uses shaped lattice transfer on periods at most \(MD<\sqrt X\), where \(M\) is the original weight period. The periodic low products use periods at most \(MD^2\) and the exact residue count. These bounds apply to both \(H\) and \(J\), so the comparisons needed for \(\|ab(J-H)\|_Q\) retain their original raw-square payment.

Keep degree 1500 and the original Bonferroni prime cutoff, with auxiliary period logarithm below \(118\,044\,000\). For each auxiliary term against \(Y_X\), apply the near-linear Gaussian transfer with \(\eta=2^{-60000}\). The even part of each auxiliary period is at most \(64\), and \(118044000+120007<207800000\) verifies its range. Products with the low part of \(H\) use periods at most \(2^{118044000}D\). The dyadic spacing estimate pays the high part even after summing the polynomial coefficient and subset bounds. The five resulting error exponents are
\[
(-11471,\,-103851475,\,-44769413,\,-14477478,\,-4425).
\]
The modular Bonferroni remainder stays below \(2^{-1484}\). The AP reserve is \(52015\).  · 

The two scalers agreed that the outward raw rows sum to \(r=286536866534223249\) at scale \(10^{-18}\). I added the mixed transfer charge
\[
\left\lfloor\sqrt{\frac{16r\,10^{18}}{4503^2}}\right\rfloor+2
=\boxed{475497565800728}
\]
to each signed row before the final rounding. Both shifted endpoints are \(X-\sigma,2X-\sigma\) for the same literal integer shift \(\sigma\), so their floor difference is exactly \(N\). The earlier calculation covers the interval up to \(2^{290\,000\,000}\), where the stronger frozen bounds take over.



Run python3 -I -B a303656-stage-L20-ranked/replay_dyadic_denominator.py . full hex against the pinned #2646 sources.
