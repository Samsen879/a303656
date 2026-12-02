The signed lattice transfer now works beyond the square-root period guard, with the original signed test and full \(Q_I\). Both strict scalers passed at **\(X\ge 2^{394\,000\,000}\)** using the frozen 24400-cut inputs.

| Scaler | Strict A303656 exception ceiling in \((X,2X]\) |
|---|---:|
| Physical moment | **15.2227649736611621%** |
| Safe moment | **15.2272181617279058%** |

These bounds hold for every real \(X\) in that half-line, with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). The onset advances by \(190{,}240{,}000\) in \(\log_2 X\). The later \(2^{584\,240\,000}\) onset retains its tighter ceilings. I replayed both strict scalers and reused the certified full-modulus and tail receipts.  · 

### Signed lattice transfer

Let \(q\ge1\), \(s=2^{v_2(q)}\), and \(L=1+\log q\). Let \(F\) be any complex \(q\)-periodic function with \(\lvert F\rvert\le B\). For any nonempty multiset of integer shifts \(\sigma\in[0,X/2]\), write \(Y_X\) for the average of \(r_2(n-\sigma)/\pi\) and \(J_q\) for its modular Gaussian norm profile, with the same multiplicities. If \(X\ge16,\ 0<\eta\le 1/128,\ 2sq\le\eta^2X\), then
\[
\boxed{\left|\frac1X\sum_{X<n\le2X}Y_X(n)F(n)-\mathbb E_q[J_qF]\right|
 \le B\left(256\eta+\frac{16}{\sqrt X}
       +\frac{256 L^2}{\eta}\sqrt{\frac qX}\right).}
\]
For bounded \(s\) this reaches periods \(q\le X^{1-\varepsilon}\) for every fixed \(\varepsilon>0\). It applies to the actual adaptive signed function at each \(X\), since its only test-function input is the supremum bound.

**Hard endpoints.** For each shift, use the difference of the two closed disks of radii \(\sqrt{2X-\sigma}\) and \(\sqrt{X-\sigma}\). Smooth each disk by convolving with eight copies of the uniform density on \([-\eta\sqrt X,\eta\sqrt X]^2\). The integral of each disk is unchanged. The smoothing differs from the hard disk only within distance \(12\eta\sqrt X\) of its boundary. Counting the affected lattice points by unit squares enlarges this strip by at most one. Its area bound, divided by \(\pi X\), is \(72\eta+6/\sqrt X\) per disk. Thus this step pays for both literal endpoints against \(|F|\), before averaging the shifts.

**Primitive frequencies.** Expand \(F\) on \(\mathbb Z/q\). For a primitive frequency \(a/d\), write \(d=s_dm\) with \(m\) odd. Complete the smoothed disk sum by Poisson summation in the two coordinates modulo \(d\). Its zero dual vector gives exactly the modular norm main term. At a nonzero dual vector \(k\), the odd Gauss factors have total modulus \(m\) and phase
\[
e_m\!\left(-\overline{4as_d}\,\lVert k\rVert^2\right).
\]
This follows by completing the square modulo \(m\) and applies at every odd prime-power depth. The unit Gauss bounds give modulus at most \(2s_d\) for the product of the two even factors. The even coefficient is fixed once \(a\bmod s_d\) is fixed.

Set \(U=2d^2/(\eta^2X)\) and \(\beta(t)=\min(1,(U/t)^4)\). The disk transform divided by \(\pi X\) is bounded at \(k/d\) by \(2\beta(\lVert k\rVert^2)\), by the eight box factors. For a fixed even numerator, group the odd phases by \(n=\lVert k\rVert^2\bmod m\). Inversion permutes the odd unit numerators, so their squared sum is bounded by Parseval over all \(m\) frequencies. **Distinct dual norms congruent modulo \(m\) are grouped before squaring.** The weighted Cauchy bound for these groups is
\[
\sum_{b\bmod m}\left(\sum_{\substack{n\ge1\\ n\equiv b\ (m)}} r_2(n)\beta(n)\right)^2
\le
\left(1+\frac{4U}{3m}\right)\sum_{n\ge1}r_2(n)^2\beta(n).
\]
Indeed, each progression has \(\beta\)-mass at most \(1+m^{-1}\int_0^\infty\beta(t)\,dt\). The range condition gives \(U\le m\). Using \(r_2(n)^2\le16d_4(n)\) and \(\sum_{n\le y}d_4(n)\le y(1+\log y)^3\), partial summation gives
\[
\sum_{n\ge1}r_2(n)^2\beta(n)
 \le 64U(1+\log_+U)^3\int_0^\infty e^{-3v}(1+v)^3\,dv
 <64U(1+\log_+U)^3 .
\]
The integral is \(26/27\). Including both Gauss factors and summing the even numerators gives the squared primitive-block bound
\[
\sum_{a\bmod d}^{*}|E_{a,d}|^2
\le \frac{16}{d}\left(1+\frac{4U}{3m}\right)
       \sum_{n\ge1}r_2(n)^2\beta(n)
<\frac{2^{13}dL^3}{\eta^2X}.
\]
Here \(E_{a,d}\) is the normalized smoothed error for one disk. Summing over \(d\mid q\) costs \(\sum_{d\mid q}d\le qL\). Parseval for \(F\) and Cauchy give \(128 B L^2\eta^{-1}\sqrt{q/X}\) per disk. The shift contributes only a unit phase. Subtraction of the two disks and averaging the genuine labels prove the estimate.

### Whole-window payment

Use \(q=680Q_I\), \(s=64\), \(\log_2q<292119629\), and \(\eta=2^{-400}\). The signed test and the periodic count terms fit with \(B\le2^{24}\). At the new onset the signed smoothing, boundary, Fourier and periodic-count exponents are bounded respectively by
\[
(-368,\,-196999972,\,-50939695,\,-101880347).
\]
The inherited **raw** conductor split still works with the full \(Q\). Its three exponents are \((-86974154,-4999927,-9071918)\). The AP reserve is \(168390\). No prime or depth is removed from either modulus. 

For \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\), changing \(1/X\) to \(1/N_X\) multiplies the transfer error by \(X/N_X\) and adds at most \(B/(2N_X)\), since \(|N_X-X|\le1/2\) and \(\mathbb E_q J_q=1\). Each integer shift preserves the exact difference of floors. This fits within the existing allowance. The early-interval raw bound uses its frozen norm estimate through \(2^{769856518}\), where the stronger old whole-window cap takes over. The new spectral condition has ample slack at the current phase guard \(393702158\). Further lowering the onset in this allocation first requires changing that phase guard or its associated payments.

The strict runs returned complete-tail ceiling `375913635795596043` on the \(10^{-24}\) scale and the following exact \(10^{-18}\) ledger.

| Scaler | Once-rounded payment | Final numerator |
|---|---:|---:|
| Safe | `152047980032272648` | `152272181617279058` |
| Physical | `152003448151605211` | `152227649736611621` |



From the parent workspace root run `python3 -I -B a303656-stage-L20-ranked/replay_signed_near_linear.py . full hex`. Run `python3 -I -B a303656-stage-L20-ranked/control_signed_near_linear.py` for the exact controls.
