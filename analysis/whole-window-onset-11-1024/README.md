# Fractional effective onset L=11/1024 with an explicit split-Euler bridge

**The whole-window replay passes at \(L=11/1024\).** With the frozen physical inputs, for every real \(X\ge 2^{11\cdot2^{40}}\), the A303656 exception density on \((X,2X]\), divided by \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Moment input | Cap |
|---|---:|
| Safe \(K_{42}<2/3\) | **246.986385225694 ppm** |
| Physical \(K_{42}<277/1000\) | **246.802315142148 ppm** |

This moves the onset earlier by a factor of \(1024/11\) in \(\log X\), with looser caps than at \(L=1\). Both complete directed tails, the full \(2^{28}\) signed scan, and both exact window scalers passed in the assembled run.

### The Euler bounds extend below \(\log Z=32\)

Write \(\lambda=\log Z\), \(C_j(Z)=\prod_{p\le Z,\ p\equiv j\ (4)}(1-1/p)^{-1}\), and \(W_0(Z)\) for the signed Gaussian reciprocal divisor mass of the original inert projection through \(Z\). For **every real \(Z\ge8\cdot10^9\)**,
\[
 C_1(Z)^2<\frac{301}{500}\lambda,\qquad
 C_3(Z)^2<\frac43\lambda,\qquad
 W_0(Z)^2<\frac{38}{5}\lambda.
\]
The third bound is slightly stronger than the inherited \(7.61\lambda\) used in the replay.

For either class, BMOR bounds the error in \(\theta(x;4,j)\) by \(x/(840\log x)\). Partial summation bounds the absolute error in the reciprocal prime sum, relative to its logarithmic main term and limiting constant, by \(1/(840\lambda)+3/(1680\lambda^2)\). The omitted higher Euler powers have the favorable sign. Squaring therefore costs at most \(e^{u(\lambda)}\), where \(u(\lambda)=1/(420\lambda)+1/(280\lambda^2)\). Since \(\log(8\cdot10^9)>22\), all three checks can use \(e^{u(\lambda)}<1/(1-u(22))\). [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5) · [Split-product partial summation](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-279/archive-excerpts/M1/source2138/AP_MERTENS_REFINEMENT.md)

The split and inert limiting prefactors are \(e^\gamma(\pi/8)\prod_{p\equiv3(4)}(1-p^{-2})\) and \(e^\gamma(\pi/4)\prod_{p\equiv1(4)}(1-p^{-2})\). The latter uses the exact complementary product identity. Retaining the first five inert square factors and the first three split square factors gives rational upper bounds \(s=197074944/327511835\) and \(i=(891/500)(11/14)\prod_{p=5,13,17}(1-p^{-2})\). For the signed mass, use the exact identity
\[
 W_0(Z)=\frac{25}{9}\,C_3(Z)
           \prod_{\substack{p\le Z\\p\equiv3(4)}}(1-p^{-2}).
\]
It is important to keep the unsimplified bound \(i\) in this last check. With \(P_5=88473600/102932291\), the three directed rational comparisons are
\[
 \frac{s}{1-u(22)}<\frac{301}{500},\qquad
 \frac{i}{1-u(22)}<\frac43,\qquad
 \left(\frac{25P_5}{9}\right)^2\frac{i}{1-u(22)}<\frac{38}{5}.
\]
The full reservoirs add at most \(K=.334H_3^2+.49H_5^2\) of new prime log mass. Thus the squared split and inert mass bounds extend to the full moduli with factors \(1/(1-2\omega)\) and \(1/(1-\omega)^2\), respectively, where \(\omega=K/((Z-1)\lambda)\). This uses the actual added-prime support and keeps the complete prime powers. [Exact inert divisor weights](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-279/archive-excerpts/M1/source2138/agent_tail/INERT_SIGNED_PROJECTION.md)

### Physical point and remaining obstruction

The replay uses \(Z=3\cdot2^{40}\), \(H_3=H_5=10^6\), the full \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\), and the original full inert \(Q_I\). Here \(28<\log Z<29\). The ordinary and full-reduced-set prime slopes follow directly from \(2/(840\cdot28)+5/Z<10^{-4}\). The ordinary Mertens bounds used in the raw transfer already cover this range. The signed terminal cutoff is \(2^{41}<Z\), and its remaining inert mass on \((2^{41},Z]\) and from both reservoirs is paid under the original \(47/500\) allowance. [Rosser–Schoenfeld, Theorem 8](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=7) · [Frozen physical transfer](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-309/README.md)

The lattice slack exceeds \(65{,}844{,}106{,}046\), \(c\ge2^{42}\) suffices for the repeated-label coefficient \(7\), and the actual retained depths are \(v_5(Q)=17\), \(v_{17}(Q)=10\). The endpoint-valid envelopes are frozen over the real half-line. For each integral label shift \(\sigma\), the two physical endpoints \(X-\sigma,2X-\sigma\) keep the same label multiset and satisfy
\[
 \lfloor2X-\sigma\rfloor-\lfloor X-\sigma\rfloor
   =\lfloor2X\rfloor-\lfloor X\rfloor.
\]

| Replay quantity | Exact result |
|---|---:|
| Atanh / power complete-tail ceilings, \(10^{-24}\) | 51811090888618 / 51709875183364 |
| Charged complete tail, \(10^{-24}\) | 51811090888619 |
| Direct signed scan, safe / physical, \(10^{-18}\) | 260729295887 / 168074281863 |
| Once-rounded payment, safe / physical, \(10^{-18}\) | 22784800219284 / 22600730135738 |

The next constraint is the combination of the inherited order floor \(H_j\ge10^6\) and the budget guard \(\omega<1/100\). They force \(K\ge824{,}000{,}000{,}000\) and
\[
 Z>Z_-:=82{,}400{,}000{,}000{,}000/29.
\]
Indeed, if \(Z<3\cdot2^{40}\), use \(\log Z<29\) in the inflation guard. For larger \(Z\) the inequality is automatic. The **separate-size certificate** \(1.001Z+K+230\log2<\tfrac12\log X\) consequently fails at onset for \(L\le9/1024\). For \(L\le7/1024\), even the **actual** lattice requirement fails under that same inflation guard: \(\log Q\ge\theta(Z)>.9999Z_->L2^{49}\log2\). Thus a further reduction past that point needs a better reservoir inflation bound, a lower proved order floor, or a different raw modulus requirement.


## Independent root replay

The comparison with L=1 is [#2487](https://github.com/Samsen879/a303656/pull/2487). Keep that tighter later cap. This proof is not a pointwise resolution. The L<=9/1024 and L<=7/1024 exclusions are tied to the stated retained-order and budget guards; they are not universal obstructions.

Run `python3 -B replay_11_1024.py /path/to/analysis/research-index` with the [Wave 314 input tree](https://github.com/Samsen879/a303656/tree/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index). Snapshot replay receipts are included; `sha256sum -c SHA256SUMS` verifies the package.

